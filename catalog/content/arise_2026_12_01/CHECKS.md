# Executed checks — Arise writing delivery

1 December 2026. Windows PowerShell; existing Python 3.13.17 interpreter, with -B and without -O. Synthetic fixtures and temporary directories only. No user campaign saves were read or migrated.

## Source and content checks

- Refetched Catalog main and PR #3/#4 heads before editing. Baseline main: 4dc972459cbbe4a0ff3ac0ff8f83e271c7065fe9.
- Compared all thirteen carried-forward authored/data files with git-show bytes at their exact draft heads: passed. Ten SCP files, the Pressure Falling opening and two depot-v2 files are unchanged.
- Checked the six new scene groups: 26 IN, 20 MM, 17 PF, 12 LC, 9 KW and 10 BF passages, **94 total**. IDs are unique and sequential; every passage has a matching condition row in its separate author file: passed.
- Checked local Markdown file destinations in the new writing and carried-forward drafts: passed for the writing. The review index's CHECKS.md link is completed by this record and checked again before publication.
- Verified depot-v1 SHA-256: 8b397ae8cd72cf5ed59c330c0572e34922579726740edbeed9fca957044a6ae4. Default selection remains depot_v1/library.json.
- Verified that no full recruitment-document snapshot is present. It is omitted at Ian's request.

These structural checks do not infer narrative truth or run the proposed passages in a simulation.

## Required integrity check

Executed:

    python -B tools/refresh_component_releases.py --component catalog
    python -B catalog/verify_catalog.py

Passed on the writing delivery: 283 pinned source files; 44 existing concepts; release approval false; 41 Planned and 3 In Development; preserved historical archive bindings; v1 responses 1,000 variants and optional v2 responses 1,104. The manifest refresh itself is not test evidence.

After adding this record and the final editorial clarifications, refresh and verification are run again before publication. The PR reports that final result. No joined release manifest or dependency pin is changed.

## Content and response unit checks

Executed the following suite after correcting the carried-over negative fixture:

    python -B -m unittest tools.tests.test_content_expansion_v2 tools.tests.test_scripted_responses tools.tests.test_scripted_response_expansion tools.tests.test_shared_response_contract tools.tests.test_campaign_records

**52 tests passed**, no skips, in 13.140 seconds. These cover optional v2 counts and all new variants, unchanged v1 prefix/default/hash, literal received text and exact receipts, actor/snapshot/state conflicts, preserved campaign guards and existing schema failures.

The initial six-module run had one failure and one timeout error. The copied negative test changed receipt.exact to a string with no required placeholder, so validation rejected it for missing fact slots before the expected anchor diagnostic. The corrected mutation keeps {receipt_text} but adds an unauthorized prefix; it now tests the intended exact-anchor rejection without weakening the validator or changing any authored result.

## Isolated import check and timing limitation

The unmodified test_standalone_catalog test hit its existing 90-second subprocess limit on this checkout.

Reran **the same test and assertions**, changing only the subprocess timeout to 300 seconds in an uncommitted runner using unittest.mock.patch. **One test passed in 100.588 seconds.** The repository's test timeout and assertions were not edited. It still verifies that foreign same-named modules cannot supply Catalog code, using an isolated child interpreter and temporary working directory.

This longer-timeout success does not turn the original 90-second run into a pass. Keep that environmental timing limit visible when reproducing the check.

## Scope not tested

No Engine or App consumer run, new campaign creation, live provider call, playthrough, anomaly effect, medical action, custody transfer, persisted NPC decision or native saved-campaign reload was executed. No editorial specialist approval, canon adoption or launch readiness follows from these checks.

Final publication also requires git diff --cached --check and confirmation that only the intended Catalog repository files are staged. Exact commit and draft PR are reported after publication.
