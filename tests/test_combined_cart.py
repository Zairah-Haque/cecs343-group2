"""
Issue 109:Combining cart and shipping pages combined.
Route-level tests for the combined shopping cart and checkout page.

Route tests verify /shipping displays cart contents, customers can remove
teas, the empty-cart message appears, and checkout shows order details.
"""



import pytest

from app import Tea, app, customer, database


@pytest.fixture
def cart_client(monkeypatch):
    """Give each test an isolated cart, order list, and Flask client."""
    monkeypatch.setattr(customer.shopping_cart, "teas", [])
    monkeypatch.setattr(customer, "checkout_order", None)
    monkeypatch.setattr(customer, "orders", [])
    monkeypatch.setattr(database, "orders", {})
    monkeypatch.setattr(database, "next_order_id", 1)
    monkeypatch.setitem(app.config, "TESTING", True)
    return app.test_client()


def test_cart_icon_opens_shipping_page_with_cart_contents(cart_client):
    green_tea = Tea(1, "Green Tea", "Green", "Floral", "Light and fresh", 10.00)
    customer.shopping_cart.teas.append(green_tea)

    home = cart_client.get("/")
    response = cart_client.get("/shipping")
    page = response.get_data(as_text=True)

    assert b'href="/shipping"' in home.data
    assert response.status_code == 200
    assert "Green Tea" in page
    assert '<p class="quantity-label">Quantity <strong>1</strong></p>' in page
    assert "$10.00" in page


def test_cart_page_allows_removing_one_tea(cart_client):
    green_tea = Tea(1, "Green Tea", "Green", "Floral", "Light and fresh", 10.00)
    earl_grey = Tea(2, "Earl Grey", "Black", "Citrus", "Bergamot", 4.50)
    customer.shopping_cart.teas.extend([green_tea, earl_grey])

    cart_page = cart_client.get("/cart")
    assert "Remove one Green Tea from cart" in cart_page.get_data(as_text=True)

    response = cart_client.post("/cart/remove/1", follow_redirects=True)
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Green Tea" not in page
    assert "Earl Grey" in page
    assert "$4.50" in page


def test_removing_last_tea_shows_empty_cart_message(cart_client):
    green_tea = Tea(1, "Green Tea", "Green", "Floral", "Light and fresh", 10.00)
    customer.shopping_cart.teas.append(green_tea)

    response = cart_client.post("/cart/remove/1", follow_redirects=True)
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Your cart is empty." in page


def test_checkout_displays_order_on_checkout_page(cart_client):
    green_tea = Tea(1, "Green Tea", "Green", "Floral", "Light and fresh", 10.00)
    customer.shopping_cart.teas.append(green_tea)

    response = cart_client.post("/checkout", follow_redirects=True)
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Checkout" in page
    assert "Green Tea" in page
    assert '<p class="quantity-label">Quantity <strong>1</strong></p>' in page
    assert "$10.00" in page
