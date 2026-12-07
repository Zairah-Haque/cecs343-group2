Decision: We combined the cart and shipping page into one page. There were also minor adjustments when the cart page would pop up(ex. the page does not pop-up right after an item has been added to cart but rather the user has to click on a cart icon). 

Becuase: It felt too cumbersome to navigate between the two options, it fulfills requirements for pr #7 adding shipping page & #10 adding item to cart.

Rejected: 
- Keeping the shipping and cart pages on different pages because it was very confusing to navigate the site when we have two pages that function similarly. 
- Cart page being opened after every addition made to the cart because it ruined the user experience as users would continuously have to return to the landing page by  pressing a back button.

Cost: If the decision were reversed it would cost the the pages to once again separated and having the html and app.py would have to be rewritten with two pages in mind, which chnages the structure of the main application code and its tests. 

```mermaid
flowchart TD
 cart["Cart page"] -->|POST /checkout| checkout["checkout route in app.py"]
 checkout -->|creates| order["Order"]
 checkout -->|GET /checkout| summary["Order summary"]'''
