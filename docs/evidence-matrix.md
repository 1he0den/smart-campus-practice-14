# Evidence matrix

Repository: https://github.com/1he0den/smart-campus-practice-14. Original source and history: https://github.com/1he0den/smart-campus-code-based-track.

## Traceability

| Issue | Owner and labels | Branch | Implementation commit | PR | Reviewer | Test evidence | Actual merge state |
|---|---|---|---|---|---|---|---|
| [#1](https://github.com/1he0den/smart-campus-practice-14/issues/1), feedback | 1he0den; bug, practice-14 | fix/duration-feedback | [ab47d8c](https://github.com/1he0den/smart-campus-practice-14/commit/ab47d8ce113be90fe0933ee1b5d131435bf013ab) | [#3](https://github.com/1he0den/smart-campus-practice-14/pull/3) | Human approval absent; Copilot quota notice only | D1/D2; 32/32; before/after browser JSON and screenshots | Merged by 1he0den without recorded human approval; issue automatically closed |
| [#2](https://github.com/1he0den/smart-campus-practice-14/issues/2), regression test | 1he0den; testing, practice-14 | fix/duration-feedback | [ab47d8c](https://github.com/1he0den/smart-campus-practice-14/commit/ab47d8ce113be90fe0933ee1b5d131435bf013ab) | [#3](https://github.com/1he0den/smart-campus-practice-14/pull/3) | Independent human review remains incomplete | D1–D4; before-fix 3 expected failures; final 32 passes | Same merge; issue automatically closed |
| Submission materials | Repository owner; assigned teammate checks below | docs/practice14-submission | Resolve practice14-submission tag for final delivery | [PR #4](https://github.com/1he0den/smart-campus-practice-14/pull/4) | Review requested from rauantuken06 and KozhabergenovNurzhan; actual response pending | Raw logs, report/PDF, screenshot inventory, preservation utility | NO MERGE — Awaiting Human Review |

Baseline: `d6d5994970248bbf9241dd5f509132b750922ee0`. Original upstream HEAD: `e81d0396227659954a235e5ba671ec6fa6eda645`. Actual implementation merge: `f72e128c4772e16e14ccc137ce46c42790878601`. [merge-status.json](../evidence/logs/merge-status.json) records the GitHub state and bot review. The final delivery hash is recorded in the PR description and delivery-references.txt alongside the checkout; the tag resolves it without trying to embed a commit's hash inside itself.

## Assigned team checks

| Participant | Student ID | GitHub | Assigned responsibility | Verified completed contribution |
|---|---|---|---|---|
| Rauan Tuken | 24B032069 | rauantuken06 | Independently test duration validation, exact feedback, and correction flow; leave review comments | Not yet recorded |
| Nurzhan Kozhabergenov | 24B050485 | KozhabergenovNurzhan | Independently verify overlap/blocked/adjacency and booking preservation; review report and evidence | Not yet recorded |

Class: Thursday, 2 PM (Asia/Qyzylorda). Names, IDs and class time were supplied by the user. Reviewer usernames were verified against GitHub's collaborator list; review requests to rauantuken06 and KozhabergenovNurzhan succeeded. Responsibilities are assigned tasks, not claims of work already completed. Repository owner `1he0den` performed the recorded PR #3 merge; the owner's full name/ID and membership relationship have not been supplied.

## Evidence files

All paths below are relative to `evidence/`. Capture success and exact visited URLs are recorded in `logs/screenshot-capture.json`; check that file for any unavailable page. New captures show actual application/GitHub pages; the test screenshots show raw log files in a browser rather than a simulated terminal.

| Requirement | Evidence |
|---|---|
| Running application | screenshots/running-application.png |
| Repository | screenshots/github-repository.png |
| Baseline commit | screenshots/github-baseline-commit.png |
| Both issues | screenshots/github-issue-1.png; screenshots/github-issue-2.png |
| Issue list | screenshots/github-issue-list.png (closed issues remain visible in the all-issues view) |
| Feature branch | screenshots/github-feature-branch.png |
| Original feedback | screenshots/validation-before-desktop.png; screenshots/validation-before-mobile.png; logs/browser-before.json |
| Improved feedback | screenshots/validation-after-desktop.png; screenshots/validation-after-mobile.png; logs/browser-after.json |
| Baseline tests | logs/baseline-tests.txt; screenshots/baseline-test-log.png |
| Expected regression failures | logs/regression-before-fix.txt |
| Final tests | logs/final-tests.txt; screenshots/final-test-log.png; logs/submission-tests.txt |
| Pull request description and actual merge status | screenshots/github-pull-request.png; screenshots/github-merge-status.png; logs/merge-status.json |
| Actual code diff | screenshots/github-code-diff.png; logs/implementation.diff |
| Human review conversation | Unavailable: no human comments or approval recorded at inspection. Do not substitute the bot quota notice. |
| AI review findings | docs/ai-review-log.md; screenshots/ai-review-log.png |
| Git history | logs/final-history.txt; screenshots/github-final-history.png |
| Decision/data preservation | logs/preservation.txt; docs/scripts/verify-preservation.mjs |
| Final inspection | logs/final-inspection.json |
| Documentation PR and review request | [PR #4](https://github.com/1he0den/smart-campus-practice-14/pull/4); screenshots/github-documentation-pr.png; logs/documentation-pr-status.json |

The [screenshot inventory](screenshot-inventory.md) reports which files were actually created. No deployment, public hosted demo, independent human test output, or approval is claimed. Source under src/, the existing interface and fixtures, historical PDFs, and inherited sreenshots/ are preserved. README/.gitignore setup changes, one validation module, one new test file, and docs/evidence support files constitute the assignment changes.
