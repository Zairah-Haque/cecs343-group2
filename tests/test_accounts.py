"""Tests for Issue #106: customer accounts (sign up, sign in, sign out,
account page and the account's orders page).

Unit tests call Database directly. Route tests go through Flask's test
client. Each test gets its own copy of the customers and backup, so new
accounts never leak into other tests.
"""

import pytest

from app import Catalog, Database, app, backup, customer, database

EMAIL = "kekoa@example.com"
PASSWORD = "Oolong-Hour-42"


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(database, "customers", dict(database.customers))
    monkeypatch.setattr(backup, "passwords", dict(backup.passwords))
    monkeypatch.setattr(database, "orders", dict(database.orders))
    monkeypatch.setattr(database, "next_order_id", database.next_order_id)
    return app.test_client()


def sign_up(client, email=EMAIL, password=PASSWORD, confirm=None):
    return client.post(
        "/signup",
        data={
            "email": email,
            "password": password,
            "confirm_password": password if confirm is None else confirm,
        },
    )


def sign_in(client, email=EMAIL, password=PASSWORD):
    return client.post("/signin", data={"email": email, "password": password})


def signed_in_id(client):
    with client.session_transaction() as current:
        return current.get("customer_id")


# Unit tests: Database
def test_create_customer_stores_only_a_password_hash():
    store = Database(catalog=Catalog(teas=[]))

    created = store.create_customer(EMAIL, PASSWORD)

    assert store.customers[created.customer_id] is created
    assert created.email == EMAIL
    assert PASSWORD.encode() not in created.passwords.digest
    assert created.passwords.verify(PASSWORD) is True


def test_create_customer_rejects_a_duplicate_email_in_any_case():
    store = Database(catalog=Catalog(teas=[]))
    store.create_customer(EMAIL, PASSWORD)

    with pytest.raises(ValueError):
        store.create_customer("  KEKOA@Example.com ", "another-password")
    assert len(store.customers) == 1


def test_find_by_email_returns_the_matching_customer_or_none():
    store = Database(catalog=Catalog(teas=[]))
    first = store.create_customer("first@example.com", PASSWORD)
    second = store.create_customer("second@example.com", PASSWORD)

    assert store.find_by_email("SECOND@example.com") is second
    assert store.find_by_email("first@example.com") is first
    assert store.find_by_email("nobody@example.com") is None
    assert first.customer_id != second.customer_id


# Route tests: pages
def test_signup_and_signin_pages_load(client):
    signup_page = client.get("/signup")
    signin_page = client.get("/signin")

    assert signup_page.status_code == 200
    assert "Create account" in signup_page.get_data(as_text=True)
    assert signin_page.status_code == 200
    assert "Sign in" in signin_page.get_data(as_text=True)


def test_home_page_shows_sign_in_links_when_signed_out(client):
    page = client.get("/").get_data(as_text=True)

    assert 'href="/signin"' in page
    assert 'href="/signup"' in page
    assert "Sign out" not in page


# Route tests: sign up
def test_signing_up_creates_an_account_and_signs_the_customer_in(client):
    response = sign_up(client)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/account")
    created = database.find_by_email(EMAIL)
    assert created is not None
    assert signed_in_id(client) == created.customer_id
    page = client.get("/").get_data(as_text=True)
    assert f"Signed in as {EMAIL}" in page
    assert "Sign out" in page


def test_signing_up_adds_the_hash_but_not_the_password_to_the_backup(client):
    sign_up(client)

    created = database.find_by_email(EMAIL)
    backed_up = backup.passwords[created.customer_id]
    assert backed_up.verify(PASSWORD) is True
    assert PASSWORD.encode() not in backed_up.digest
    assert PASSWORD.encode() not in backed_up.salt


@pytest.mark.parametrize(
    ("email", "password", "confirm", "message"),
    [
        ("", PASSWORD, None, "Email is required."),
        ("not-an-email", PASSWORD, None, "Enter a valid email address."),
        (EMAIL, "", "", "Password is required."),
        (EMAIL, "short", None, "Password must be at least 8 characters."),
        (EMAIL, PASSWORD, "Different-Password-1", "Passwords do not match."),
    ],
)
def test_invalid_signup_shows_an_error_and_creates_nothing(client, email, password, confirm, message):
    count_before = len(database.customers)

    response = sign_up(client, email, password, confirm)

    assert response.status_code == 400
    assert message in response.get_data(as_text=True)
    assert len(database.customers) == count_before
    assert signed_in_id(client) is None


def test_signing_up_with_a_used_email_is_rejected(client):
    sign_up(client)
    client.post("/signout")

    response = sign_up(client, email=EMAIL.upper(), password="Another-Pass-99")

    assert response.status_code == 400
    page = response.get_data(as_text=True)
    assert "That email is already registered. You can sign in instead." in page
    assert 'href="/signin"' in page
    assert database.find_by_email(EMAIL).passwords.verify(PASSWORD) is True


# Route tests: sign in and sign out
def test_signing_in_with_the_right_password_signs_the_customer_in(client):
    sign_up(client)
    client.post("/signout")

    response = sign_in(client)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/account")
    assert signed_in_id(client) == database.find_by_email(EMAIL).customer_id


@pytest.mark.parametrize(
    ("email", "password"),
    [(EMAIL, "Wrong-Password-1"), ("nobody@example.com", PASSWORD)],
)
def test_wrong_password_or_unknown_email_is_rejected_with_the_same_message(client, email, password):
    sign_up(client)
    client.post("/signout")

    response = sign_in(client, email, password)

    assert response.status_code == 401
    assert "Incorrect email or password." in response.get_data(as_text=True)
    assert signed_in_id(client) is None


def test_signing_out_clears_the_session(client):
    sign_up(client)

    response = client.post("/signout")

    assert response.status_code == 302
    assert signed_in_id(client) is None
    page = client.get("/").get_data(as_text=True)
    assert "Sign out" not in page
    assert 'href="/signin"' in page


def test_signing_in_with_a_blank_field_says_what_is_missing(client):
    response = sign_in(client, email="", password="")

    assert response.status_code == 400
    assert "Enter your email and password." in response.get_data(as_text=True)
    assert signed_in_id(client) is None


# Route tests: account page and orders page
def test_home_page_shows_my_account_link_when_signed_in(client):
    sign_up(client)

    page = client.get("/").get_data(as_text=True)

    assert 'href="/account"' in page


def test_account_page_shows_the_signed_in_customers_details(client):
    sign_up(client)

    response = client.get("/account")

    assert response.status_code == 200
    page = response.get_data(as_text=True)
    assert EMAIL in page
    assert 'href="/account/orders"' in page


@pytest.mark.parametrize("path", ["/account", "/account/orders"])
def test_account_pages_send_signed_out_visitors_to_sign_in(client, path):
    response = client.get(path)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/signin")


def test_orders_page_shows_each_order_and_its_status(client):
    sign_up(client)
    client.post("/cart/add/1")
    client.post("/checkout")
    client.post("/cart/add/2")
    client.post("/checkout")
    signed_in = database.find_by_email(EMAIL)
    first_order, second_order = signed_in.orders
    first_order.shipped = True

    page = client.get("/account/orders").get_data(as_text=True)

    assert f"Order {first_order.order_id}" in page
    assert f"Order {second_order.order_id}" in page
    first_card = page.split(f"Order {first_order.order_id}</h2>")[1].split("</li>")[0]
    second_card = page.split(f"Order {second_order.order_id}</h2>")[1].split("</li>")[0]
    assert "Green Tea" in first_card and "Shipped" in first_card
    assert "Black Tea" in second_card and "Not shipped yet" in second_card


def test_orders_page_with_no_orders_says_so(client):
    sign_up(client)

    page = client.get("/account/orders").get_data(as_text=True)

    assert "You have not placed any orders yet." in page


def test_signed_in_cart_and_orders_belong_to_that_account_only(client):
    guest_cart_before = list(customer.shopping_cart.teas)
    guest_orders_before = list(customer.orders)
    sign_up(client)
    client.post("/cart/add/1")
    client.post("/checkout")
    client.post("/signout")

    other = app.test_client()
    sign_up(other, email="other@example.com")
    other_page = other.get("/account/orders").get_data(as_text=True)

    assert len(database.find_by_email(EMAIL).orders) == 1
    assert "You have not placed any orders yet." in other_page
    assert customer.shopping_cart.teas == guest_cart_before
    assert customer.orders == guest_orders_before
