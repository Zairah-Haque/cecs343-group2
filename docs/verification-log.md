
## PR #155 2026-12-07 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: A draft of my M4 contribution report from the merge history and the Verification Log.
Generated: docs/contributions/Biltzeebub.md: the four sections, about 45 lines.
Claimed: The report lists every PR I authored and merged, and its Generated and Verified sections match my log entries.
Verified: I compared the PR list with GitHub's search of merged PRs authored by Biltzeebub (18 results), and the line counts with each PR's Files changed tab. Each Verified line matches a log entry on the date given.
Not verified: Whether a grader counts the never-committed Issue #13 class-exercise test as generated code that needed reporting. [minor]
Disposition: Accepted as drafted.

## PR #150 2026-12-07 @Ivanluu005
Tool and mode: ChatGPT, Work.
Requested: Prepare my individual contribution report and move Santie0's report into `docs/contributions/`.
AI use: ChatGPT drafted the 32-line `docs/contributions/Ivanluu005.md`; no code or tests were generated.
Generated: The report text; PR #150 also renamed Santie0's report from `contributions/` to `docs/contributions/`.
Claimed: The report lists my merged pull requests and summarizes AI use and verification.
Verified: Compared the listed pull requests with GitHub's merged history and inspected PR #150's diff; it adds the report and moves Santie0's report. The merged report's description of PR #149 needs correction because #149 renamed `toast.js` without changing its contents.
Not verified: The report's exact AI-authored line counts for earlier PRs; corrections to its #149 description are not part of merged PR #150.
Disposition: Merged; correct the #149 description in a follow-up.

## PR #149 2026-12-07 @Ivanluu005
Tool and mode: ChatGPT, Work (AI-generated content from PR #147 was carried into this change).
Requested: Bring the contribution report and verification-log update from PR #147 into the branch and move `toast.js` into the app's static directory.
AI use: The 54-line Santie0 contribution report is recorded as ChatGPT-generated in PR #147; PR #149 itself only moved that report, synced log text, and renamed `toast.js` with 100% similarity.
Generated: No new code or tests; report/log text from #147 was included.
Claimed: `toast.js` is at `tea-catalog-code/static/toast.js`, and Santie0's report and the PR #147 log entry are present.
Verified: PR #149's diff shows the toast file as an unchanged rename and shows the report and log additions.
Not verified: The report's contents against Santie0's complete PR history; the log text added for #147 repeats other entries.
Disposition: Merged; AI-generated report content is attributed to PR #147.

## PR #147 2026-12-06 @Santie0
Tool and mode: ChatGPT, Work
Requested: Generate individual contribution report based on requirements on M4 assignment.  
Generated: 54 lines
Claimed: Created contribution report based from verification logs. 
Verified: Checked if all PRs in the contribution report with the verification logs and PR history. And I added the PRs that were missing from the report. 
Not verified: If all dates are accurate. [minor]
Disposition:  Accepted as drafted. 

## PR #148 2026-12-07 @Ivanluu005
Tool and mode: ChatGPT, Work.
Requested: Make the cart and shipping pages match the tea shop's main-page styling.
AI use: ChatGPT drafted the CSS and assisted with the shipping route/template edits.
Generated: About 487 added lines in `style.css`, plus route/template edits; PR totals 511 additions and 18 deletions, and the exact AI-authored share was not tracked.
Claimed: The cart and shipping pages use the tea shop's visual style.
Verified: Reviewed the PR diff; it changes `app.py`, `style.css`, and `templates/shipping.html`. No post-change test or browser result was recorded in the Verification Log.
Not verified: Responsive behavior and the rendered shipping page after merge; no test result is attached to this PR in the current log.
Disposition: Merged; AI assistance and the unverified checks are recorded here.

## PR #144 2026-12-07 @kekoavan
Tool and mode: Claude
Requested: Customer accounts for Issue #106: sign up, sign in, sign out, an account page and an orders page showing each order's status, with tests for each acceptance criterion.
Generated: Changes to tea-catalog-code/app.py (account routes, current_customer() helper, Database.create_customer and find_by_email), templates account.html and my_account.html, account links in home.html, static/account.css, tests/test_accounts.py (25 tests), and decision record 0006.
Claimed: Each #106 acceptance criterion is met and tested; cart and orders belong to the signed-in customer; passwords are stored only as salted hashes.
Verified: I ran python -m pytest on the branch: 81 passed. I ran the app locally and checked sign up, sign in, wrong password, duplicate email, sign out, and the orders page. Claude also planted bugs on a scratch copy (cart ignoring the signed-in customer, status always "Shipped", orders page showing every customer's orders, missing blank-email message) and each made a test fail; I did not repeat this myself.
Not verified: Guests still share one demo cart. Accounts and orders reset when the app restarts. There is no limit on repeated sign-in attempts. Nothing in the app marks an order "Shipped" yet, so that status was only tested by setting it directly. [minor]
Disposition: Accepted as generated.


## PR #121 2026-12-06 @Santie0
Tool and mode: ChatGPT, Work
Requested: Add new code to app.py to render new html for shipping and checkout page. And revise the related tests to check the new html. 
Generated: 21 lines
Claimed: Added new code to render html for shipping and checkout page. And revised test code to check new html.  
Verified: Ran CI test and all of them passed. Ran on fresh Codespace and html renders properly. 
Not verified: If all buttons on new html page works. [minor]
Disposition: Accepted after being approved. 

## PR #134 2026-12-06 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: The figures and wording to update README ## Coverage for v1.0 (M4 Part 1).
Generated: Updated Coverage lines: total 91%, app.py 97%, from CI run #204 on main at 447ae8e.
Claimed: The figures match the CI run on main at 447ae8e, and the command is the one CI runs.
Verified: I opened CI run #204 on main (commit 447ae8e) and read the pytest step's log: 56 passed on Python 3.12.16, TOTAL 91% (825 statements, 76 missed), tea-catalog-code/app.py 97% (173 statements, 6 missed). The command matches the pytest step in .github/workflows/ci.yml. Claude ran the same command locally on Python 3.12 at 447ae8e and got the same figures.
Not verified: Whether code merged after this PR, before the v1.0 tag, changes the figures. [minor]
Disposition: Accepted as drafted.

## PR #122 2026-12-06 @Zairah-Haque
Tool and mode: ChatGPT, Work
Requested: Add code in app.py to render the new shipping and checkout HTML pages, and revise the related tests to check the rendered pages.
Generated: 21 lines of code and revised tests for the new HTML.
Claimed: The application renders the new shipping and checkout pages, and the tests check their rendered output.
Verified: The CI tests passed, and the pages rendered properly in a fresh Codespace.
Not verified: Whether all buttons on the new pages work. [minor]
Disposition: Accepted after approval.

## PR #121 2026-12-06 @Santie0
Tool and mode: ChatGPT, Work
Requested: Create roles and what to say for each member on demo day. 
Generated: 22 lines
Claimed: Assigned roles for each member and an estimation on how long the presentation will take. 
Verified: Checked features that will be shown with requirements.md and which member was assigned to each issues. 
Not verified: If the actual time for presentation will be below or over the estimated time. [minor]
Disposition: Accepted after being approved. 

##PR #119 2026-12-06 @Santie0
Tool and mode: ChatGPT, Work
Requested: Add new code to app.py to render new html homepage, and revise test code to check new html. 
Generated: 25 lines
Claimed: Added code to app.py to render html homepage. And added revised test code to test new html homepage. 
Verified: Ran CI test and all of them passed. Ran on fresh Codespace and html renders properly. 
Not verified: If all buttons on new html page works [minor]. 
Disposition: Accepted after being approved. 

## PR #111 2026-12-06 @Zairah-Haque
Tool and mode: ChatGPT, Work
Requested: Combine the cart and shipping pages into one tab.
Generated: AI-assisted changes to app.py. The PR diff shows 48 lines added and 16 removed; I did not separate the AI-written lines from other edits.
Claimed: The cart and shipping information appear together on one page.
Verified: GitHub shows the PR was approved and its check passed (1/1).
Not verified: Whether every cart and shipping interaction works beyond the checks shown in GitHub. [minor]
Disposition: Accepted after approval.

## PR #102 2026-11-22 @Zairah-Haque
Tool and mode: ChatGPT (Codex), test generation.
Requested: Tests for Issue #19, preventing duplicate orders when checkout is submitted repeatedly.
Generated: tests/test_checkout_duplicates.py with a unit test that calls Database.create_order() 100 times and a route test that submits POST /checkout 100 times. No application code was changed.
Claimed: The tests check that repeated sequential submissions create only one order.
Verified: Both generated tests passed.
Not verified: Simultaneous requests weren’t tested. The check-and-create logic may still allow duplicates if requests overlap. No fixed-clock fixture is needed because the code does not use time.[minor]
Disposition: Accepted for sequential repeated submissions; simultaneous submissions remain unverified.

## PR #136 2026-12-06 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: The Verification Log entry for PR #134, and the title and description for PR #136.
Generated: The 8-line #134 entry in docs/verification-log.md, and the PR #136 title and description.
Claimed: The #134 entry has all seven fields, and its figures match CI run #204.
Verified: I compared the entry's figures with the pytest step of CI run #204 (TOTAL 91%, app.py 97%) and checked on the compare page that Files changed listed only docs/verification-log.md, with the new entry above the #102 entry.
Not verified: Whether the #134 entry should have been in #134 itself; it was added after that merge. [minor]
Disposition: Accepted as drafted. This entry was added after the merge, in PR #143.

## PR #101 2026-11-22 @kekoavan
Tool and mode: Claude
Requested: Tests for Issue #20 showing stored passwords and backups contain no readable passwords.
Generated: tests/test_passwords.py with 7 unit tests. No application code changed.
Claimed: Passwords are stored only as a salt and PBKDF2 hash, the backup copies only those, and the tests fail if that breaks.
Verified: I ran the suite: 50 passed. I planted four bugs on a scratch copy of app.py (plaintext digest, fixed salt, backup leak, verify always true) and each made at least one new test fail.
Not verified: No route-level test, since no route handles passwords. The demo password is still written in plain text in app.py line 130 (source code, not the database or backup). [minor]
Disposition: Accepted as drafted.

## PR #93 2026 - 11 - 22 @Santie0
Tool: ChatGPT, Work
Requested: Add separate unit and route tests for removing tea from the cart.
Generated: One unit test and six route tests for tests/test_remove_from_cart.py.
Claimed: The unit test checks that removing a tea removes one matching copy. The route tests check removing a tea, keeping other teas in the cart, showing “Your cart is empty.” after the last tea is removed, removing the selected tea, reducing quantity by one, and displaying the empty-cart message for an already empty cart.
Verified: Reviewed the tests against the repository’s ShoppingCart.remove method, and ran test which all passed. 
Not verified: Whether code runs in GitHub Codespaces. [minor]
Disposition: Accepted after review. 

## PR #92 2026-11-22 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: Tests for Issue #10 (add a tea to the cart) covering each acceptance-criteria scenario: main path, unavailable tea, 99-item limit and cart service failure.
Generated: tests/test_cart.py with 7 tests (2 unit tests on ShoppingCart, 5 route tests through Flask's test client) and a #10 line in CHANGELOG.md. No application code changed.
Claimed: Each acceptance-criteria scenario in Issue #10 is covered by a passing test at unit and route level, and the tests fail if the behaviour breaks.
Verified: I ran the full suite on a copy of main at a8e1993 with the new file: 35 passed (Python 3.13). I broke app.py five ways on a scratch copy (cart limit 99 to 100, unavailable check removed, no rollback on failure, add not appending, quantity not incrementing); each break made at least one new test fail, and app.py was restored afterwards. I compared the expected messages in the tests with the strings in app.py. This PR's CI check passed.
Not verified: A CI run on Python 3.12 other than this PR's own check. The "cart service is unavailable" scenario is simulated with a patched add() that raises, because no separate cart service exists. The README coverage number is out of date once these tests merge; it is refreshed in the last README PR. [minor]
Disposition: Accepted as drafted.

## PR #91 2026-11-22 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: A ## Coverage section in README.md with the total from the last CI run on main and the command that produced it (M3 requirement).
Generated: A new ## Coverage section above ## Verification debt: total 79%, app.py 75%, date 2026-11-21, and the command pytest --cov=. --cov-report=term.
Claimed: The numbers come from the CI run on main after PR #90 merged, and the command is the one CI runs.
Verified: The pytest step of the Actions run on main commit a8e1993 (Python 3.12) printed TOTAL 79% and app.py 75% with 28 tests passed. The command in the README is the same as the pytest step in .github/workflows/ci.yml.
Not verified: Whether the number changes if more tests merge before the deadline; it is updated if so. Whether the grader wants the total with or without the test files, since the Canvas wording only asks for the number from the last CI run. [minor]

## PR #89 2026-11-22 @Ivanluu005
Tool and mode: ChatGPT, Work.
Requested: Add a performance test for the catalog's two-second response target with 100 simultaneous users.
AI use: ChatGPT drafted the performance test.
Generated: An 81-line test in `tea-catalog-code/test_catalog_performance.py`.
Claimed: The test checks that at least 95% of catalog requests return HTTP 200 within two seconds during the test's 100-user waves.
Verified: In the pytest output shared in chat (date not shown), 27 tests passed and this test failed: 0 of 2,000 requests met the two-second limit.
Not verified: The cause of the failure, whether the limit is met in a stable CI environment, and whether later changes resolved it.
Disposition: Merged; the recorded run failed the stated performance threshold.

## PR #83 2026-11-22 @Ivanluu005
Tool and mode: ChatGPT, Work (code assistance).
Requested: Refactor shopping-cart rendering for clarity while grouping repeated teas by quantity.
AI use: ChatGPT assisted with the cart-rendering code; the PR contains 42 additions and 10 deletions, but the exact AI-authored portion was not tracked.
Generated: Changes to `_render_cart` in `tea-catalog-code/app.py`; no tests were added.
Claimed: The cart groups repeated copies of a tea and calculates the subtotal by quantity.
Verified: Inspected the PR diff and confirmed the changes are limited to `app.py`; no test result for this PR was recorded.
Not verified: Behavior under cart-removal and quantity edge cases.
Disposition: Merged; AI assistance and missing test evidence are recorded here.

## PR #90 2026-11-21 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: Changes so CI reports test coverage and runs on release branches (M3 requirements).
Generated: pytest-cov added to requirements.txt; ci.yml changed to run pytest --cov=. --cov-report=term and to trigger on release/** as well as main.
Claimed: CI still passes, prints a coverage table, and also runs for pushes and pull requests on release/** branches.
Verified: I parsed ci.yml as YAML (triggers main and release/** for push and pull_request). I applied both file changes to a copy of main at 807a9c2 in a clean virtual environment (Python 3.13) and ran the CI test step three times: each run passed 28 tests and printed the coverage table (TOTAL 79%, includes test files). This PR's CI check passed.
Not verified: A CI run on Python 3.12 other than this PR's own check. Whether CI triggers on a release/** branch, since none exists yet. Whether the 100-simultaneous-users timing test in tea-catalog-code/test_catalog_performance.py stays under its limit on the CI runner. [minor]
Disposition: Accepted as drafted.

## PR #87 2026-11-21 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: A root CHANGELOG.md for the v0.9-beta release (M3 requirement): one line per closed M3 Issue, with its number.
Generated: CHANGELOG.md with a v0.9-beta section listing #7, #8, #13 and #14, each with its Issue title.
Claimed: The file lists every closed M3 Issue and only those, with the number and title as on GitHub.
Verified: I compared each line with the Issue title and state from the GitHub API on 2026-11-21: #7, #8, #13 and #14 are closed in the M3 milestone and the titles match. #10 is still open and is not listed; #18, #19 and #20 are on M4. The Issue #14 timeline shows PR #83 referencing it.
Not verified: Whether the grader accepts this wording and layout (the format comes from the Canvas requirement as summarized in my task notes, not from an example). Whether #8, which was closed with only commit references and no merged PR, counts as closed. Whether #10 closes or moves to M4 before the tag, which would change this file. [minor]
Disposition: Accepted as drafted.

## PR #86 2026 - 11 - 21 @Santie0
Tool: ChatGPT, Work
Requested: Add a unit test for test_shipping.py and test_tea_catalog_page.py.
Generated: One unit test per file. 
Claimed: For test_shipping.py, the test checks that Database.create_order places the cart's tea in a new, unshipped order, sets it as checkout_order, adds it to the customer's orders, and clears the cart. For test_tea_catalog.py, the test calls teas_page() directly with a Flask request context and checks that the catalog tea's name, description, and price appear in the rendered page.
Verified: Ran tests with current code and all tests passed. 
Not verified: What would fail if main code was changed, and whether tests would run in Codespace in Github. [moderate] 
Disposition: Accepted after review from members. 

## PR #85 2026-11-21 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: Verification Log entries for PR #84 (tests for Issue #13) and PR #76 (README licensing and CI badge), which were merged without entries.
Generated: Two log entries, one for #84 and one for #76, and this entry.
Claimed: Each entry records only what was checked for its PR, and the entries are in newest-first order with one blank line between them.
Verified: I compared the entries with the merged PRs. #84 adds only tests/test_home_filter.py and #76 changes only the README Licensing and CI sections. The Files changed tab shows only docs/verification-log.md with three entries added.
Not verified: Whether the date format in the headings matches the teammates' entries, which use several formats. [minor]
Disposition: Accepted as drafted.

## PR #84 2026-11-21 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: Acceptance criteria and tests for Issue #13 (browse teas by type and profile), so the Issue can be closed with a PR.
Generated: The acceptance-criteria text added to Issue #13, and tests/test_home_filter.py with 5 unit tests of Catalog.filter and 6 route tests of GET /. No application code changed.
Claimed: The criteria describe what the main page does today, and each criterion is covered by a passing unit test and a passing route test.
Verified: I read home() and Catalog.filter in app.py against the criteria. I ran the full suite on main with the new file: 25 passed. I broke the type comparison in Catalog.filter on a scratch copy and 6 of the 11 new tests failed. The CI run on main after the merge (de01cbc) passed, and Issue #13 closed with the merge.
Not verified: Whether the team accepts filters instead of the tabs in the use case. How the page looks in a browser. No CI run happened on the PR branch itself before the merge. [minor]
Disposition: Accepted as drafted. The entry was added after the merge, in PR #85.

## PR #80 2026 - 11 - 21 @Santie0
Tool: ChatGPT, Work
Requested: Code testing the shipping page based off of Issue #7 acceptance criteria.  
Generated: 95 lines
Claimed: Generated code that tests the shipping page based off of Issue #7 acceptance criteria. 
Verified: Ran pytest of generated code, once with old app.py code and a second time with revised app.py code. First time, 4 tests failed with Assertation Error. Second time, all tests passed.    
Not verified: Whether code will run on a new codespace. [minor] 
Disposition: Accepted after reviews from group members. 

## PR #77 2026 - 11 - 21 @Santie0
Tool: ChatGPT, Work
Requested: Revised code to fix failures for tests for catalog and shipping page. 
Generated: 306 lines
Claimed: Generated revised code that addressed failures in the test code for catalog and shipping page. 
Verified: Ran pytest of catalog and shipping page tests with newly revised code. All of the tests passed.   
Not verified: Whether code will run on a new codespace. [minor] 
Disposition: Accepted after reviews from group members. 

## PR #76 2026-11-19 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: A cleanup of the README Licensing and CI sections: replace the pasted notes with a clean licence statement, and replace the link to one past CI run with the ci.yml status badge.
Generated: A rewritten Licensing section (Apache License 2.0, link to LICENSE, one line on the Flask and pytest licences) and a CI badge for main.
Claimed: The statement matches the LICENSE file, the dependency licences are correct, and the badge points to the ci.yml workflow on main.
Verified: I read the LICENSE file (Apache 2.0) and GitHub reports Apache-2.0 for the repo. PyPI lists Flask 3.1.3 as BSD-3-Clause and pytest 9.2.0 as MIT, checked 2026-11-19. The badge and workflow URLs return HTTP 200. A diff against main shows only the Licensing and CI sections changed. The CI run on main after the merge (d88b1a5) passed.
Not verified: Whether the removed line "Copyright, Display Patch Notes for Updates" was a course requirement. The dependency licences for later versions, since requirements.txt does not pin versions. [minor]
Disposition: Accepted as drafted. The entry was added after the merge, in PR #85.

## PR #73 2026-11-19 @Biltzeebub
Tool and mode: Claude, chat
Requested: Exact wording to update the PR #64 log entry after a fresh-Codespace test on main, and the log entry for this PR.
Generated: Two line edits to the #64 entry (Verified: appended the 2026-11-19 Codespace result; Not verified: narrowed to release/0.9) and this entry.
Claimed: The edits record only what I ran: fresh Codespace on main, README commands, pytest passed, and /, /teas and /cart loaded.
Verified: I ran the Codespace test myself on 2026-11-19. The devcontainer installs requirements.txt on creation (read from .devcontainer/devcontainer.json). The Files changed tab shows only the two #64 lines and this new entry.
Not verified: The pytest test count (I saw the 100% progress marker, not "1 passed"). A fresh Codespace on release/0.9, which does not exist yet. [minor]
Disposition: Accepted as drafted.

## PR #72 2026-11-19 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: Corrected wording for the #13 entry (heading, Tool and mode, Disposition), after checking whether the #13 test was ever committed.
Generated: A replacement #13 entry of about 9 lines, a commit message and a PR description.
Claimed: The heading and Disposition are accurate: #13 is an Issue number with no PR, and the catalog-sort test is not in the repo.
Verified: The diff changes only the #13 heading and adds the Tool and mode and Disposition lines (+3 -1). The names get_catalog, harvest_year and price_per_gram appear in no code or test file, only in this log.
Not verified: Whether the test was ever written or run outside the repo, for example locally or in a chat. [minor]
Disposition: Accepted as drafted.

## PR #71 2026-11-19 @Biltzeebub
Tool and mode: Claude, chat
Requested: Draft Verification Log entries for PRs #59 and #64 from the repo history and earlier chats, and restore the entries lost in the PR #70 merge (all of #13 and the end of #14).
Generated: Two new entries (about 16 lines), the restored text for #13 and #14 (about 9 lines), and corrected Verified, Not verified and Disposition lines for #70.
Claimed: Each new entry matches what its PR changed and how it was checked; the restored #13 and #14 text matches the original file at commit 9cd19d5.
Verified: Compared each new entry against its PR's Files changed tab: #59 is two renames with 0 lines changed, #64 is README +20/-2. Compared the restored #13 and #14 text with the original file in the History tab at commit 9cd19d5.
Not verified: Whether the Verified lines of #59 and #64 describe exactly what I did, beyond the Codespace run. [minor]
Disposition: Accepted after editing the Verified and Disposition lines to match what I did.

## PR #70 2026-11-19 @Biltzeebub
Tool and mode: Claude, chat (single prompt)
Requested: Reorder the 12 existing log entries newest first and return the full file text to paste.
Generated: The 12 entries in new order with blank lines normalized, no entry text added or removed.
Claimed: Only the order and the spacing between entries changed; entry wording is unchanged.
Verified: The Files changed view showed the lowercase file name and the entries in newest-first order.
Not verified: The paste dropped the end of #14 and all of #13, which I found after the merge and restored in PR #71. The other entries were not compared character by character when merged. [minor]
Disposition: Accepted, then corrected in PR #71.

## PR #69 2026 - 11 - 16 @Santie0
Tool: ChatGPT, Work
Requested: Tasks left to do for the completion of M3 and M4. 
Generated: 22 lines
Claimed: Generate table with the tasks that are left to do to complete the criteria for M3 and M4. 
Verified: Looked at tasks generated to see if it corresponds with the cirterias needed for M3 and M4.  
Not verified: Whether there are other tasks missing in the table. [minor] 
Disposition: Accepted as drafted. 

## PR #67 2026-11-18 @Ivanluu005
Tool and mode: Not recorded.
Requested: Add the PR #58 record to the Verification Log and correct the log filename's capitalization.
AI use: Not recorded for PR #67; the entry it added reports ChatGPT use for PR #58, not for PR #67 itself.
Generated: Eight lines in the verification log; no code or tests.
Claimed: The log includes a record of the M2 decision-record work in PR #58.
Verified: The PR diff adds the #58 log entry and changes the log file path; inspected the added text.
Not verified: Whether the PR #58 activity details and verification claim were complete.
Disposition: Merged; AI use for this log-edit PR remains unconfirmed.

## PR #64 2026-11-15 @Biltzeebub
Tool and mode: Claude, chat
Requested: README run and test commands, so a fresh Codespace can start the app and run the tests using only the README (M3 requirement).
Generated: A "Running" and a "Testing" section for README.md, about 20 lines: pip install -r requirements.txt, cd tea-catalog-code, flask --app app run, the local URL, and pytest.
Claimed: Running those commands from the repository root starts the app and runs the tests.
Verified: The committed text is identical to the draft (checked against the diff). The commands were run on a scratch copy of the repo (pytest: 1 passed; /, /teas and /cart returned HTTP 200), and I ran them in a fresh Codespace on the PR branch, where they passed. Fresh Codespace on main, 2026-11-19: pytest passed; the app loaded at /, /teas and /cart using the README commands.
Not verified: A fresh Codespace on release/0.9 (the branch does not exist yet). [minor]
Disposition: Accepted as drafted, no edits.

## PR #63 2026 - 11 - 15 @Santie0
No AI on PR #63

## PR #62 2026 - 11 - 15 @Santie0
No AI on PR #62

## PR #59 2026-11-15 @Biltzeebub
Tool and mode: Claude, chat
Requested: Steps to move PROCESS.md and Verification-log.md into docs/ using the GitHub website (Lab 4 step 3), and a PR description.
Generated: A step-by-step procedure and a What/Why/How PR description. No file content was generated.
Claimed: Both files move into docs/ with history intact and no content change.
Verified: The comparison page showed 2 commits and 2 files changed, both "File renamed without changes". The merged diff has 0 lines changed.
Not verified: Whether any other file still refers to the old root paths; I did not search. [minor]
Disposition: Used the procedure and the PR description as given.

## PR #58 2026-11-11 @Ivanluu005
Tool and mode: ChatGPT, Work.
Requested: Identify M2 gaps and rename/add decision records.
AI use: ChatGPT Work generated the list of M2 gaps; the record does not say whether ChatGPT drafted the decision-record text.
Generated: A list of M2 areas not yet addressed; PR changes also renamed decision records and added the Tea-details decision record.
Claimed: The decision-record files were updated for M2.
Verified: The PR changed the decision files in `docs/decisions/`; the prior log says their placement and format were checked.
Not verified: Whether the gap list covered every M2 requirement or whether all decision text was reviewed against the team's actual design.
Disposition: Merged; AI use is now stated explicitly.

## PR #57 2026-11-11 @Ivanluu005
Tool and mode: Not recorded.
Requested: Move the Codespaces configuration to `.devcontainer/devcontainer.json`.
AI use: Not recorded in the PR or existing Verification Log.
Generated: No file-content changes; the PR is a file move.
Claimed: Codespaces can find the configuration at the expected path.
Verified: The diff reports zero additions and deletions and the file is at `.devcontainer/devcontainer.json`.
Not verified: That a fresh Codespace started successfully; no startup result is recorded here.
Disposition: Merged; AI use and Codespace startup remain unconfirmed.

## PR #55 2026 - 11 - 16 @Santie0
Tool: ChatGPT, Work
Requested: Code to test tea catalog page
Generated: 114 lines
Claimed: Code will test the tea catalog page according to the acceptance criteria of Issue #8. 
Verified: Looked to see if code corresponds with what's written for the acceptance criteria of Issue #8. Ran confest.py to see if it works, 2 tests failed with AssertationError and 5 tests passed. 
Not verified: Whether code runs on a new codespace in Github and what caused the 2 tests to fail. [moderate]
Disposition: Accepted after other members looked over it. 

## PR #43 2026 - 11 - 4 @Santie0
Tool: ChatGPT, Work
Requested: Code for tea catalog  
Generated: 323 lines, one test function 
Claimed: Code will show tea catalog once ran, along with working implementations for other functions of the shop.   
Verified: Looked over code to see if it matches with what's needed in catalog. Ran the test function to see whether it passes or fails the test. 
Not verified: Whether code runs on a new codespace in Github. [moderate]
Disposition: Accepted after other members looked over it. 

## PR #35 2026 - 10 - 28 @Santie0
Tool: ChatGPT, Work
Requested: Decision of copying Tea object's detail, along with the because, rejecteds, and costs. And a mermaid diagram for separating database.py into a different file. 
Generated: 26 lines
Claimed: A decision that would fix a problem that might occur down the line and it's reasons, costs, and why other decisions were rejected. And a Mermaid diagram of how files would change if database.py is separated. 
Verified: Looked over previous mermaid diagrams to see if new diagram changes files that are on the previous diagram. Checked if mermaid diagram renders. 
Not verified: Did not check whether the implementation copies every Tea field. And did not verify the estimate about files changed for a future edit. [moderate]
Disposition: Accepted as drafted.  

## PR #28 2026-10-14 @Ivanluu005
Tool and mode: ChatGPT, Work (question brainstorming).
Requested: Add open questions, owners, dates, and defaults for catalog browsing and cart behavior.
AI use: ChatGPT helped brainstorm the open questions; the exact generated wording and line count were not recorded.
Generated: Four open-question entries in `docs/requirements.md`.
Claimed: Each question has a Shop Owner, date, and default.
Verified: Inspected the PR diff and confirmed it adds the four open-question entries.
Not verified: Whether the Shop Owner reviewed the questions or approved the defaults.
Disposition: Merged; AI brainstorming is disclosed, with exact text provenance untracked.

## PR #21 2026-10-07 @Ivanluu005
Tool and mode: Not recorded.
Requested: Add specific roles to the requirements' Actors section.
AI use: Not recorded in the PR or existing Verification Log.
Generated: No AI-generated code or tests identified; the requirements file adds four actor names.
Claimed: The requirements list Customer, Shop Owner, Seller, and Logistics.
Verified: Inspected the PR diff and confirmed those roles were added.
Not verified: Whether the team approved the final actor list.
Disposition: Merged; AI use remains unconfirmed.

## PR #33 2026 - 10 - 26 @Santie0
Tool: ChatGPT, Work
Requested: Two mermaid diagram, one showing the classes needed and it's inheritance type. A second diagram showing the implementations for each class. And a table ranking how many times a file is imported. 
Generated: 101 lines
Claimed: Two mermaid diagrams, one diagram showing the classes and it's inheritance needed for the shop. A second one showing the implementations for each class. And a table showing the number of imports a file has, and the amount of files that import it.  
Verified: Looked over diagram to see if it has everything listed for what's needed in the shop. And compared the number of files imported on the table with the diagram created. Checked if mermaid diagram renders. 
Not verified: Did not confirm the ranking against the code. [moderate] 
Disposition: Accepted as drafted. 

## PR #32 2026 - 10 - 21 @Zairah-Haque
Requested: ChatGPT Work, a sequence diagram 
Generated: 72 lines
Claimed: Both mermaid and Sequence diagram merged into Architecture.md to show costumer interaction flow and function/class interactions. 
Verified: Looked over diagram and slide to see if it corresponds. 
Not verified: N/A

## PR #31 2026 - 10 - 21 @Zairah-Haque
Requested: ChatGPT Work, a sequence diagram 
Generated: 26 lines
Claimed: Sequence diagram to show customer interaction flow. 
Verified: Looked over diagram and slide to see if it corresponds. 
Not verified: N/A

## PR #30 2026-10-19 @Zairah-Haque
Requested: ChatGPT Work, a mermaid diagram 
Generated: 36 lines
Claimed: Mermaid diagram created from use cases. 
Verified: Looked over diagram and slides to see if it corresponds. 
Not verified: N/A

## PR #12 2026-09-23 @kekoavan
Requested: ChatGPT Work, a pytest test for viewing tea information. 
Generated: 23 lines, one test function
Claimed: Customers can view tea name, description, and price at /teas. 
Verified: Ran it, code and test files were created and inspected.
Not verified: Whether the pytest test passes [minor]

## PR #7 2026-09-23 @Santie0 
Tool: ChatGPT, Work 
Requested: A pytest test for the shipping page
Generated: 8 lines, one test function
Claimed: Fails now, passes once the shipping page displays the customer’s cart
Verified: Ran it. Fails with AssertionError because the shipping page is not implemented.
Not verified: That the client fixture, /shipping route, and session format match the implementation [moderate]
Disposition: Rejected after running and failing. 

## PR #10 2026-09-23 @Zairah-Haque
Requested : ChatGPT Work . A pytest test for adding selected tea to cart .
Generated : 6 lines. One test function .
Claimed : Test is running and pytest has configured. Has buttons that display "add to cart" and "Cart". And cart displays "selected tea". 
Verified : All displayed buttons can be clicked. 
Not verified : user can not select an actual tea. [ severe ]

## PR #14 2026-09-23 @Ivanluu005
Requested: ChatGPT Work, A pytest for removing selected tea from cart.
Generated: 9 lines, one test function
Claimed: Fails until the tea catalog compiler and primary tea typologies exist.
Verified: Test runs and passes
Not Verified: Test execution and integration. [major]

## PR #1 2026-09-09 @Ivanluu005
Tool and mode: Not recorded.
Requested: Add the Apache License 2.0 text.
AI use: Not recorded in the PR or existing Verification Log.
Generated: No code or tests; the PR adds the license text.
Claimed: The repository includes the Apache License 2.0.
Verified: Inspected the PR diff and confirmed it adds a `LICENSE` file headed Apache License, Version 2.0.
Not verified: Whether the license text was copied from the canonical source or reviewed for the repository's intended licensing.
Disposition: Merged; AI use remains unconfirmed.

## Issue #13 (class exercise, no PR) 2026-09-23 @Biltzeebub
Tool and mode: Claude, Cowork
Requested: One pytest test for "Compile Tea Catalog and Typology" — teas sorted by type, then harvest year, then price per gram — that fails today and passes once built.
Generated: One fixture (in-memory DB, 3 seeded teas), one test function. 34 lines.
Claimed: get_catalog() returns teas ordered by type, then harvest_year, then price_per_gram.
Verified: Not run.
Not verified: whether the test executes at all — app.database and app.catalog don't exist yet, so it may fail on import before ever reaching the assertion. [moderate]
Disposition: Not committed; the test is not in the repo.

