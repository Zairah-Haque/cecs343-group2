## Pull requests

- #1: Added the Apache 2.0 license.
- #21: Added customer, shop owner, seller, and logistics actors to the requirements.
- #28: Added open questions and defaults for catalog browsing, unavailable teas, duplicate orders, and order details.
- #57: Moved the Codespaces configuration to `.devcontainer/devcontainer.json`.
- #58: Renamed the decision records and added decision documentation.
- #67: Added the verification-log record for PR #58 and corrected the log filename’s capitalization.
- #83: Refactored shopping-cart rendering and quantity grouping in `app.py`.
- #89: Added an 81-line performance test for the catalog’s two-second response target under 100 simultaneous users.
- #148: Styled the cart and shipping pages and updated the shipping route/template.
- #149: Added a report for Santie0 at the repository root, a log entry for PR #147, and toast-dismissal JavaScript. The report was filed under the wrong contributor and path.

## Generated

- #58: The Verification Log says ChatGPT Work drafted a list of M2 gaps. This was documentation, not code or tests.
- #83: I used ChatGPT assistance for the cart-rendering change (42 added and 10 removed lines); the repository does not separate AI-written lines from my edits.
- #89: ChatGPT drafted roughly 81 lines of performance-test code.
- #148: ChatGPT drafted roughly 487 lines of cart/shipping CSS and assisted with the route/template edits.
- #149: The Verification Log says ChatGPT drafted the 54-line report for Santie0. The log does not say whether the toast-dismissal JavaScript was AI-generated.
- The repository records no AI-generated code or tests for #1, #21, #28, #57, or #67.

## Verified

- 2026-11-11 (#58): The log says I checked that the decision records were in `docs/decisions`; it does not record other checks.
- 2026-09-23 (#14 record, updated in #67): The log says the generated one-function cart-removal test ran and passed, but integration was not verified.
- #83, #89, #148, and #149 have no dated verification entries in the log. In the pytest output I shared for #89 (date not recorded), 27 tests passed and the performance test failed: 0 of 2,000 requests met the two-second limit.
- The 2026-12-06 log entry added by #149 is for #147 and describes Santie0’s report; it does not verify my #149 changes or this report.

## Next time

I would check each report against the GitHub author history and required destination before merging. In #149, I submitted Santie0’s report at the repository root, so my own required report was missing and needs a corrective PR.
