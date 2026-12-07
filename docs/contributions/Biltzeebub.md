# Individual contribution report: Biltzeebub

## Pull requests

- #2: Added my coordinator role line to README.md.
- #15: Created CONTRIBUTING.md (branch, commit, pull request and review rules).
- #17: One-line update to CONTRIBUTING.md.
- #59: Moved PROCESS.md and the Verification Log into docs/ (renames only).
- #64: README run and test commands (Running and Testing sections).
- #70: Renamed the Verification Log to lowercase and reordered it newest first.
- #71: Log entries for #59 and #64; restored the #13 and #14 entries lost in #70.
- #72: Fixed the Issue #13 log entry (heading, tool and mode, disposition).
- #73: Updated the #64 log entry with a fresh-Codespace result on main.
- #76: README Apache 2.0 licensing statement and CI status badge.
- #84: Tests for Issue #13, browsing teas by type and profile (tests/test_home_filter.py).
- #85: Log entries for #84 and #76.
- #87: CHANGELOG.md with the v0.9-beta section.
- #90: CI coverage report (pytest-cov) and CI on release/** branches.
- #91: README Coverage section from the CI run on main.
- #92: Tests for Issue #10, adding a tea to the cart (tests/test_cart.py).
- #134: README Coverage updated for v1.0.
- #136: Log entry for #134.

## Generated

I used Claude (chat and Cowork) on 15 of these 18 PRs: #59, #64, #70 to #73, #76, #84, #85, #87, #90 to #92, #134 and #136. #2, #15 and #17 had no AI.

- Tests: #84, about 98 lines (11 tests); #92, about 105 lines (7 tests). Both all generated; no application code changed.
- CI config: #90, about 6 lines in ci.yml and requirements.txt, all generated.
- README and CHANGELOG text: #64 (about 20 lines), #76 (8), #87 (about 7), #91 (about 5), #134 (2), all generated.
- Log entries: the entry text in #70 to #73, #85 and #136, and the entry each other AI-assisted PR carried, was drafted by Claude; I edited it where it did not match what I did (#71).
- #59: only the procedure and the PR description were generated; no file content.
- Not in a PR: a 34-line test for Issue #13 (class exercise), generated but never committed or run.

## Verified

- Tests (#84, #92): ran the full suite (25 and 35 passed) and broke app.py on a scratch copy to confirm the new tests fail (6 of 11 for #84; every one of five breaks for #92). Log: 2026-11-21, 2026-11-22.
- CI (#90): parsed ci.yml, ran the CI test step three times on a clean copy (28 passed each), and the PR check passed. Log: 2026-11-21.
- Coverage (#91, #134): read TOTAL and app.py from the pytest step of the CI run on main. Log: 2026-11-22, 2026-12-06.
- README (#64, #76): ran the README commands in a fresh Codespace on main; checked the licence against LICENSE and PyPI. Log: 2026-11-15, 2026-11-19.
- CHANGELOG (#87): compared each line with the Issue's title and state on GitHub. Log: 2026-11-21.
- Log PRs (#70 to #73, #85, #136): compared each entry with its PR's Files changed tab and with the original file in history. Log: 2026-11-19, 2026-11-21, 2026-12-06.
- Recorded gaps: the #70 paste dropped two entries (restored in #71), and the Issue #13 test was never run (log, 2026-09-23).

## Next time

I would write each PR's Verification Log entry on that PR's branch before merging, not in a later PR. Waiting cost me three extra log-only PRs (#71, #85, #136), left #59, #64, #76, #84 and #134 merged without an entry, and the #70 rewrite dropped two entries that #71 had to restore.
