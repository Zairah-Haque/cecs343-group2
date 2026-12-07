# Individual contribution report: Santie0

## Pull requests

- #7: Pytest test for the shipping page (8 lines); the log records it as rejected after it failed.
- #33: Two Mermaid class diagrams (classes and inheritance, implementations) and an import-count table.
- #35: Decision record on copying Tea details into orders, plus a Mermaid diagram for splitting out `database.py`.
- #43: Tea catalog code, with one test function.
- #55: Tests for the tea catalog page, from Issue #8's acceptance criteria.
- #62: Renamed decisions file; the log records no AI.
- #63: Renamed decisions file; the log records no AI.
- #69: Table of the tasks left to finish M3 and M4.
- #77: Revised code to fix failing catalog and shipping page tests.
- #80: Shipping page tests from Issue #7's acceptance criteria.
- #86: One unit test each for `test_shipping.py` and `test_catalog_page.py`.
- #93: Unit and route tests for removing a tea from the cart (`tests/test_remove_from_cart.py`).
- #119: Added code in `app.py` to render new html in homepage.
- #121: Created `docs/demo.md` with each member's role for the demo.
- #140: Added code in `app.py` to render the HTML for the checkout and shipping pages. And new generated code to `test_cart.py`, `test_combined_cart.py`, and `test_remove_cart.py` so tests checks the new html. 

## Generated

I used ChatGPT (Work mode) for #7, #33, #35, #43, #55, #69, #77, #80, #86 and #93, #119, #121, #140. #62 and #63 had no AI.

- #7: about 8 lines, all generated (one test).
- #33: about 101 lines, all generated (diagrams and table).
- #35: about 26 lines, all generated (decision text and diagram).
- #43: about 323 lines, all generated (catalog code, one test).
- #55: about 114 lines, all generated (tests).
- #69: about 22 lines, all generated (task table).
- #77: about 306 lines, all generated (revised code).
- #80: about 95 lines, all generated (tests).
- #86: about 36 lines, all generated (unit tests)
- #93: about 230 lines, all generated (tests) 
- #119: about 25 lines, all generated (revised code) 
- #121: about 22 lines, (demo roles table)
- #140: about 21 lines, (revised code)

## Verified

- 2026-09-23 (#7): ran the test and it failed with an AssertionError, because the shipping page did not exist yet. Rejected.
- 2026-10-26 (#33) and 2026-10-28 (#35): checked that the diagrams render and match the earlier diagrams. I did not check them against the code.
- 2026-11-04 (#43): read the code against the catalog needs and ran its test. Did not check in fresh Codespace. 
- 2026-11-16 (#55): checked the tests against Issue #8's criteria and ran them: 5 passed, 2 failed. I did not find out why the 2 failed. Did not check in fresh Codespace. 
- 2026-11-16 (#69): compared the task table with the M3 and M4 criteria.
- 2026-11-21 (#77, #80, #86): ran pytest. For #77 all catalog and shipping tests passed. For #80, 4 tests failed on the old `app.py` and all passed on the revised one. For #86 all tests passed. Did not check in fresh Codesapce.
- 2026-11-22 (#93): read the tests against `ShoppingCart.remove` and ran them; all passed. Did not check in fresh Codespace. 
- 2026-12-6 (#119): ran tests and all of them passed. Ran new code in fresh Codespace to check if it renders properly. 
- 2026-12-6 (#121): checked roles for members against issues assignment. Checked features to show with `requirements.md`.
- #140: ran tests and all of them passed. Ran new code in fresh Codespace to check if it renders properly. 

## Next time

I would run each generated test against a deliberately broken copy of the code, and in a fresh Codespace, before merging, instead of stopping at "it ran and passed". It cost me an open "Not verified" line in six log entries. It also meant #55 was logged with 2 failing tests I could not explain, and #80 needed a second run against revised `app.py` after 4 failures.
