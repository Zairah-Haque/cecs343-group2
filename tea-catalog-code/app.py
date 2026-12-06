        subtotal=subtotal,
        message=message,
    )

@app.get("/cart")
def cart_page():
    return _render_cart()


@app.post("/cart/add/<int:tea_id>")
def add_to_cart(tea_id: int):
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
    customer.shopping_cart.remove(tea_id)
    return redirect(url_for("cart_page"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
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

    return render_template_string(
        """
        <h1>Checkout</h1>
        <p><a href="{{ url_for('shipping_page') }}">Back to cart</a></p>
        {% if order %}<h2>Order {{ order.order_id }}</h2>{% endif %}
        {% for item in items %}
          <p>{{ item.tea.name }} — Quantity: {{ item.quantity }} — ${{ '%.2f'|format(item.tea.price) }} each</p>
        {% endfor %}
        <p>Subtotal: ${{ '%.2f'|format(subtotal) }}</p>
        """,
        order=order,
        items=items,
        subtotal=subtotal,
    )


@app.get("/shipping")
def shipping_page():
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
