# Group 2 Demo Run Sheet

**Demo slot:** Group 2 is second, after Group 1.  
**Total:** 10 minutes, hard stop. Plan to use 9 minutes and keep 1 minute spare.  
**Setup:** Codespace at tag `v1.0`; no slides.

The repository has five functional features, matching the five members. This run sheet assigns the speaking slots using the members associated with the corresponding early feature/test records in the repository. Those records do not prove who implemented the feature code. Before presenting, make sure each assigned presenter is the feature's actual builder; if not, swap that person into the same slot.

| Time | Length | Feature | Presenter | What to show and say |
|---|---:|---|---|---|
| 0:00–1:30 | 1:30 | **#8 — Display available teas** | **Kekoa Van** (`kekoavan`) | Open `/teas`. Point out the tea names, descriptions, and prices. Say: “This page lets a customer see the available teas and compare their descriptions and prices.” |
| 1:30–3:00 | 1:30 | **#13 — Browse/filter the tea catalog by type and profile** | **Michael Biltz** (`Biltzeebub`) | Return to the home page. Filter for a matching type/profile, then show the failure path below. Say: “Customers can narrow the catalog by tea type and flavor profile.” |
| 3:00–4:45 | 1:45 | **#10 — Add tea to cart** | **Zairah Haque** (`Zairah-Haque`) | Clear the filters. Add the same tea twice and open the cart. Point out the tea and quantity. Say: “Adding the same tea again increases its quantity in the cart.” |
| 4:45–6:15 | 1:30 | **#14 — Remove tea from cart** | **Ivan Luu** (`IvanLuu005`) | Use the remove button once. Show that the quantity drops by one and that the remaining tea stays in the cart for checkout. Say: “The customer can remove one copy without removing the other.” |
| 6:15–9:00 | 2:45 | **#7 — Review the order/shipping page** | **Sangthian Nuansangthian** (`Santie0`) | Click **Checkout**, show the order summary with tea, quantity, and price, then open the shipping/order view. Say: “After checkout, the customer can review what is in the order before it ships.” |
| 9:00–10:00 | **1:00 spare** | Buffer | All members | Keep for a slow page load or handoff. End at the hard stop; do not add a new feature or slide. |

## Required failure path

During Michael’s catalog-filter segment, choose **Green** for type and **Malty** for profile. The repository’s seeded teas have no tea with that combination, so the page should show **“No teas match those filters. Try another combination.”** This demonstrates the missing-data/no-results path in feature #13. Click **Clear** afterward so the catalog is ready for the cart demo.

## Handoff and timing notes

- Each feature’s builder should operate that feature. Other members can speak the brief transition, but the builder should drive the demo.
- Start with the Codespace already running at `v1.0`; do not spend presentation time installing dependencies.
- Keep one tea in the cart after the remove demo so the final checkout and order view can run without resetting the app.
- Payment processing and delivery tracking are not included in these five feature demos.
