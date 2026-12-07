Decision: Every cart, checkout and shipping route finds its customer through `current_customer()` in `app.py`, which returns the signed-in customer and falls back to the shared demo customer for guests, because Issue #106 needs each account to see only its own orders.

Rejected alternatives:
- Keep one shared global customer for everyone. This needs no route changes, but every account would see the same cart and orders, so the orders page in Issue #106 could not show "the orders belonging to their account".
- Require sign-in before using the cart. Each order would always have an owner, but guests could no longer shop, and every existing cart, checkout and shipping test would need to sign in first.
- Store the cart in the Flask session cookie instead of on the Customer. Guests would get separate carts too, but orders would still need a customer to belong to, and the cart would move away from the ShoppingCart class the tests and design diagrams use.

Costs: All guests still share the demo customer's cart and orders, as before this change. Accounts, carts and orders are kept in memory, and the session secret key is random each time the app starts, so restarting the app signs everyone out and removes every account.
