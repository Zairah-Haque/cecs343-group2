from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from dataclasses import dataclass, field

from flask import Flask, redirect, render_template, render_template_string, request, session, url_for


@dataclass
class Tea:
    tea_id: int
    name: str
    type: str
    profile: str
    description: str
    price: float
    available_quantity: int | None = None


@dataclass
class Passwords:
    salt: bytes
    digest: bytes

    @classmethod
    def create(cls, password):
        salt = secrets.token_bytes(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
        return cls(salt=salt, digest=digest)

    def verify(self, password):
        candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), self.salt, 200_000)
        return hmac.compare_digest(candidate, self.digest)


@dataclass
class ShoppingCart:
    teas: list[Tea] = field(default_factory=list)

    def add(self, tea):
        self.teas.append(tea)

    def remove(self, tea_id):
        for index, tea in enumerate(self.teas):
            if tea.tea_id == tea_id:
                del self.teas[index]
                return


@dataclass
class Order:
    order_id: int
    teas: list[Tea]
    shipped: bool = False


@dataclass
class Customer:
    customer_id: int
    passwords: Passwords
    shopping_cart: ShoppingCart = field(default_factory=ShoppingCart)
    orders: list[Order] = field(default_factory=list)
    checkout_order: Order | None = None
    email: str = ""


@dataclass
class Catalog:
    teas: list[Tea]

    def filter(self, tea_type, profile):
        return [
            tea
            for tea in self.teas
            if (tea_type is None or tea.type == tea_type)
            and (profile is None or tea.profile == profile)
        ]

    def find(self, tea_id):
        return next((tea for tea in self.teas if tea.tea_id == tea_id), None)


@dataclass
class Database:
    catalog: Catalog
    customers: dict[int, Customer] = field(default_factory=dict)
    orders: dict[int, Order] = field(default_factory=dict)
    next_order_id: int = 1

    def find_by_email(self, email):
        """Return the customer with this email, or None."""
        email = email.strip().lower()
        return next(
            (customer for customer in self.customers.values() if email and customer.email == email),
            None,
        )

    def create_customer(self, email, password):
        """Create and store a customer. The password is kept only as a salted hash."""
        email = email.strip().lower()
        if self.find_by_email(email) is not None:
            raise ValueError("That email is already registered. You can sign in instead.")
        customer_id = max(self.customers, default=0) + 1
        new_customer = Customer(
            customer_id=customer_id,
            passwords=Passwords.create(password),
            email=email,
        )
        self.customers[customer_id] = new_customer
        return new_customer

    def get_teas(self):
        """Return the teas currently listed in the catalog."""
        return self.catalog.teas

    def create_order(self, customer):
        if customer.checkout_order is not None:
            return customer.checkout_order
        if not customer.shopping_cart.teas:
            return None

        order = Order(
            order_id=self.next_order_id,
            teas=list(customer.shopping_cart.teas),
        )
        self.next_order_id += 1
        self.orders[order.order_id] = order
        customer.orders.append(order)
        customer.shopping_cart.teas.clear()
        customer.checkout_order = order
        return order


@dataclass
class Backup:
    passwords: dict[int, Passwords] = field(default_factory=dict)

    def capture(self, database):
        self.passwords = {
            customer_id: Passwords(salt=value.passwords.salt, digest=value.passwords.digest)
            for customer_id, value in database.customers.items()
        }


teas = [
    Tea(1, "Green Tea", "Green", "Floral", "Light and fresh", 10.00),
    Tea(2, "Black Tea", "Black", "Malty", "Full-bodied and rich", 12.00),
    Tea(3, "Herbal Tea", "Herbal", "Minty", "Caffeine-free herbal blend", 8.00),
]
catalog = Catalog(teas=teas)
customer = Customer(customer_id=1, passwords=Passwords.create("tea-shop-demo"))
database = Database(catalog=catalog, customers={customer.customer_id: customer})
backup = Backup()
backup.capture(database)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)

MIN_PASSWORD_LENGTH = 8


def signed_in_customer():
    """Return the customer signed in on this browser, or None."""
    return database.customers.get(session.get("customer_id"))


def current_customer():
    """Return the signed-in customer, or the shared demo customer for guests."""
    return signed_in_customer() or customer


@app.context_processor
def add_signed_in_customer():
    return {"signed_in": signed_in_customer()}


def account_page(mode, error=None, email="", status=200):
    return render_template("account.html", mode=mode, error=error, email=email), status


@app.get("/signup")
def signup_page():
    return account_page("signup")


@app.post("/signup")
def signup():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    confirm = request.form.get("confirm_password", "")

    if not email:
        return account_page("signup", "Email is required.", email, 400)
    if "@" not in email or "." not in email.split("@")[-1]:
        return account_page("signup", "Enter a valid email address.", email, 400)
    if not password:
        return account_page("signup", "Password is required.", email, 400)
    if len(password) < MIN_PASSWORD_LENGTH:
        return account_page(
            "signup", f"Password must be at least {MIN_PASSWORD_LENGTH} characters.", email, 400
        )
    if password != confirm:
        return account_page("signup", "Passwords do not match.", email, 400)
    try:
        new_customer = database.create_customer(email, password)
    except ValueError as error:
        return account_page("signup", str(error), email, 400)

    backup.capture(database)
    session.clear()
    session["customer_id"] = new_customer.customer_id
    return redirect(url_for("account_overview"))


@app.get("/signin")
def signin_page():
    return account_page("signin")


@app.post("/signin")
def signin():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    if not email or not password:
        return account_page("signin", "Enter your email and password.", email, 400)
    found = database.find_by_email(email)

    if found is None or not found.passwords.verify(password):
        return account_page("signin", "Incorrect email or password.", email, 401)

    session.clear()
    session["customer_id"] = found.customer_id
    return redirect(url_for("account_overview"))


@app.post("/signout")
def signout():
    session.clear()
    return redirect(url_for("home"))


def order_summary(order):
    return {
        "order_id": order.order_id,
        "tea_names": [tea.name for tea in order.teas],
        "total": sum(tea.price for tea in order.teas),
        "status": "Shipped" if order.shipped else "Not shipped yet",
    }


@app.get("/account")
def account_overview():
    signed_in = signed_in_customer()
    if signed_in is None:
        return redirect(url_for("signin_page"))
    return render_template("my_account.html", view="overview", order_count=len(signed_in.orders))


@app.get("/account/orders")
def account_orders():
    signed_in = signed_in_customer()
    if signed_in is None:
        return redirect(url_for("signin_page"))
    orders = [order_summary(order) for order in reversed(signed_in.orders)]
    return render_template("my_account.html", view="orders", orders=orders)


@app.get("/")
def home():
    tea_type = request.args.get("type") or None
    profile = request.args.get("profile") or None
    shown_teas = catalog.filter(tea_type=tea_type, profile=profile)
    tea_types = sorted({tea.type for tea in catalog.teas})
    profiles = sorted({tea.profile for tea in catalog.teas})
    customer = current_customer()

    return render_template(
        "home.html",
        shown_teas=shown_teas,
        tea_types=tea_types,
        profiles=profiles,
        tea_type=tea_type,
        profile=profile,
        cart_count=len(customer.shopping_cart.teas),
    )

@app.get("/teas")
def teas_page():
    try:
        available_teas = database.get_teas()
    except Exception:
        available_teas = None

    return render_template_string(
        """
        <h1>Available teas</h1><p><a href="{{ url_for('home') }}">Home</a></p>
        {% if available_teas is none %}
          <p>The tea menu could not be loaded.</p>
        {% elif not available_teas %}
          <p>No teas are currently available.</p>
        {% else %}
          {% for tea in available_teas %}
            <article><h2>{{ tea.name }}</h2>
              <p>{% if tea.description %}{{ tea.description }}{% else %}No description is available.{% endif %}</p>
              <p>${{ '%.2f'|format(tea.price) }}</p>
            </article>
          {% endfor %}
        {% endif %}
        """,
        available_teas=available_teas,
    )


def _render_cart(message=None):
    customer = current_customer()
    items_by_id = {}

    for tea in customer.shopping_cart.teas:
        if tea.tea_id in items_by_id:
            items_by_id[tea.tea_id]["quantity"] += 1
        else:
            items_by_id[tea.tea_id] = {"tea": tea, "quantity": 1}

    items = list(items_by_id.values())
    subtotal = sum(
        item["tea"].price * item["quantity"]
        for item in items
    )

    return render_template(
        "cart.html",
        items=items,
        subtotal=subtotal,
        message=message,
        cart_count=len(customer.shopping_cart.teas),
    )

@app.get("/cart")
def cart_page():
    return _render_cart()


@app.post("/cart/add/<int:tea_id>")
def add_to_cart(tea_id: int):
    customer = current_customer()
    tea = catalog.find(tea_id)
    if tea is None:
        return _render_cart("That tea is unavailable.")
    if getattr(tea, "available_quantity", None) == 0:
        return _render_cart(f"{tea.name} is unavailable.")
    if len(customer.shopping_cart.teas) >= 99:
        return _render_cart("The cart limit has been reached.")

    previous_items = list(customer.shopping_cart.teas)
    try:
        customer.shopping_cart.add(tea)
    except Exception:
        customer.shopping_cart.teas[:] = previous_items
        return _render_cart("The item could not be added.")

    customer.checkout_order = None
    return redirect(url_for("cart_page"))


@app.post("/cart/remove/<int:tea_id>")
def remove_from_cart(tea_id: int):
    customer = current_customer()
    customer.shopping_cart.remove(tea_id)
    return redirect(url_for("cart_page"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    customer = current_customer()
    if request.method == "POST":
        order = database.create_order(customer)
        if order is None:
            return redirect(url_for("shipping_page"))
        return redirect(url_for("checkout"))

    order = customer.checkout_order
    if order is None:
        return _render_cart()

    items_by_id = {}
    for tea in order.teas:
        if tea.tea_id in items_by_id:
            items_by_id[tea.tea_id]["quantity"] += 1
        else:
            items_by_id[tea.tea_id] = {"tea": tea, "quantity": 1}

    items = list(items_by_id.values())
    subtotal = sum(item["tea"].price * item["quantity"] for item in items)

    return render_template(
        "checkout.html",
        order=order,
        items=items,
        subtotal=subtotal,
        cart_count=len(customer.shopping_cart.teas),
    )


@app.get("/shipping")
def shipping_page():
    customer = current_customer()
    order = customer.checkout_order
    if order is None or order.shipped:
        order = next((item for item in reversed(customer.orders) if not item.shipped), None)

    if order is None:
        return _render_cart()

    teas_to_show = order.teas
    items_by_id = {}
    for tea in teas_to_show:
        if tea.tea_id in items_by_id:
            items_by_id[tea.tea_id]["quantity"] += 1
        else:
            items_by_id[tea.tea_id] = {"tea": tea, "quantity": 1}

    return render_template_string(
        """
        <h1>Shopping cart and order details</h1><p><a href="{{ url_for('home') }}">Home</a></p>
        {% if order %}<h2>Order {{ order.order_id }}</h2>
        {% endif %}
        {% if items %}
          {% for item in items %}
            <p>{{ item.tea.name }} — Quantity: {{ item.quantity }} — ${{ '%.2f'|format(item.tea.price) }}</p>
          {% endfor %}
        {% else %}<p>Your cart has no items.</p>{% endif %}
        """,
        order=order,
        items=list(items_by_id.values()),
    )


@app.errorhandler(503)
def shipping_unavailable(error):
    return render_template_string(
        "<h1>Shipping page</h1><p>We couldn’t load your order.</p>"
    ), 503


if __name__ == "__main__":
    app.run(debug=True)
