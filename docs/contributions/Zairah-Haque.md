Pull requests
- #142 — Removed the account-creation decision from the documentation.
- #141 — Renamed and updated decision record 0005 and added its Mermaid diagram.
- #139 — Added decision record 0005 for combining the cart and shipping pages, including rationale, rejected alternatives, and cost.
- #138 — Renamed toast.js into tea-catalog-code/static/.
- #137 — Deleted template/home.html.
- #135 — Implemented toast notifications in home.html.
- #131 — Moved shipping.html into tea-catalog-code/templates/.
- #130 — Moved checkout.html into tea-catalog-code/templates/.
- #129 — Moved cart.html into tea-catalog-code/templates/.
- #127 — Moved home.html into template/.
- #126 — Moved checkout.html into template/.
- #125 — Moved shipping.html into template/.
- #124 — Moved cart.html into template/.
- #123 — Added CSS files.
- #122 — Added shipping and checkout HTML pages, rendering code, and related test updates.
- #111 — Combined the cart and shipping pages into one tab.
- #105 — Added entries for duplicate-order prevention and password encryption.
- #104 — Renamed the password test file to test_passwords.py.
- #103 — Updated the Verification Log with details for recent PRs.
- #102 — Added unit and route tests for duplicate checkout submissions.
- #32 — Added sequence and Mermaid diagrams to Architecture.md for customer and system interactions.
- #31 — Added a sequence diagram for the customer interaction flow.
- #30 — Added a Mermaid diagram based on the use cases.
- #10 — Added a pytest test for adding a selected tea to the cart.
Generated
- Code and tests: PR #10 added one six-line test function; PR #102 added two duplicate-checkout tests; PR #111 used ChatGPT, Work, for cart and shipping changes in app.py (the diff had 48 additions and 16 deletions; the AI-authored portion was not counted separately); PR #122 used ChatGPT, Work, for about 21 lines of rendering code and related test revisions.
- Documentation: PRs #30, #31, and #32 used ChatGPT, Work, for diagrams (about 36, 26, and 72 lines respectively). PRs #103 and #142 were marked AI-assisted on GitHub; their exact generated content and line counts were not recorded in the available log.
Verified
- PR #10 — Checked that the generated buttons could be clicked; the log notes that selecting an actual tea was not verified (2026-09-23).
- PRs #30, #31, and #32 — Reviewed the diagrams against the use cases or interaction flow; checked diagram rendering (2026-10-19 and 2026-10-21).
- PR #102 — Both generated tests passed; simultaneous requests were not tested (2026-11-22).
- PR #111 — GitHub showed approval and one passing check (1/1) (2026-12-06).
- PR #122 — CI tests passed, and the pages rendered in a fresh Codespace (2026-12-06).
- PRs #103 and #142 — GitHub showed approval and a passing check (1/1), but the available Verification Log does not record what was independently checked. Add detailed entries if AI generated content for these PRs.

  Next Time:
  Would update  the verification logs as I file my pull requests as it gets very lengthy to update each assisted pr at once and wastes a lot of time for looking for the assisted requests as there are many minor pull requests that get mixed up due to continuous  edits. 
