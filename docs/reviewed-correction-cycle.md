# Reviewed duration-feedback correction cycle

## Purpose and history

Implementation PR #3 was merged before recorded human approval. PR #4 later received two human approvals, but those approvals did not precede the original code merge. That history remains visible.

[PR #5](https://github.com/1he0den/smart-campus-practice-14/pull/5) explicitly reverted only the duration-feedback fix and the four tests added with it. Both teammates asked questions, received author answers, and approved its exact commit `1089007601a1d154c6d6b2261bca251c4698a16c`:

- [Nurzhan Kozhabergenov's approval](https://github.com/1he0den/smart-campus-practice-14/pull/5#pullrequestreview-6168202359).
- [Rauan Tuken's approval](https://github.com/1he0den/smart-campus-practice-14/pull/5#pullrequestreview-6168206300).

The assistant reran the 28 baseline tests and the 288-request comparison, verified both approvals on the exact head, checked that GitHub had no failed or pending checks, and merged the approved PR using the GitHub API under the user's existing authorization. The authenticated GitHub actor was `1he0den`. Merge commit: `5ba1bac18484edea4a936b91603f5c466cd8c952`.

## Reapplied fix

The new `fix/duration-feedback-reviewed` branch starts at that reviewed rollback merge. It restores the configuration-derived upper-limit message and all four associated regression tests. The application source and tests exactly match the previously tested implementation at `e3c4fe5bec92b32df17ce9c3586fba673147d58d`; booking logic, interface, fictional data and dependency files are unchanged.

Only the fresh test logs and this workflow record are additional support files. This branch is proposed into main. It must receive a genuine human approval on its own final head before merging; the PR #5 approvals do not authorize this distinct change.

## Actual validation

| Stage | Command | Actual result | Evidence |
|---|---|---|---|
| After reviewed rollback | npm test | 28 passed, 0 failed; exit 0 | evidence/logs/reviewed-fix-baseline.txt |
| Restore regression tests before fix | npm test | 29 passed, 3 failed as expected; exit 1 | evidence/logs/reviewed-fix-regression-before.json |
| Restore feedback fix | npm test | 32 passed, 0 failed; exit 0 | evidence/logs/reviewed-fix-final.txt |
| Baseline decision/data comparison | node docs/scripts/verify-preservation.mjs | 288 comparisons passed; exit 0 | evidence/logs/reviewed-fix-preservation.txt |
| Match previously tested implementation | git diff --exit-code e3c4fe5bec92b32df17ce9c3586fba673147d58d -- src test | No differences; exit 0 | Actual Git comparison during preparation |

The before-fix log stores raw stdout and stderr as JSON strings so that TAP's indentation-only diagnostic lines are preserved without changing whitespace rules. Earlier logs and report exports remain historical snapshots. Final submission materials must identify the eventual reviewed fix merge and must not describe this currently unmerged branch as completed.

## Read-only simulated review of the reapplied source diff

One Codex assistant applied the three roles below; these are not independent human approvals. The underlying source diff was inspected and its source/test contents were verified identical to the previously reviewed implementation. These are verified observations, not newly discovered vulnerabilities.

| Role | Finding / observation | File and line | Severity | Evidence and verification | Classification | Resolution |
|---|---|---|---|---|---|---|
| Security Reviewer | Invalid and excessive durations remain rejected; there are no new credentials, network calls, permissions or markup rendering. | src/validation.js:25–30 | Informational | Original and new tests pass; 288 comparisons preserve decisions; actual source diff only splits the guard and returns a string. | Confirmed | No actionable source finding. |
| Performance Reviewer | The restored check adds only constant-time validation and constructs a message for an invalid request. | src/validation.js:28–29 | Informational | Booking engine and package files are unchanged; read the actual diff. No benchmark or speedup is claimed. | Confirmed | No dependency or performance correction needed. |
| Test Reviewer | Exact engine/UI feedback, correction flow, configured limit and general invalid-input feedback have regression coverage. | test/duration-feedback.test.js:11–58 | Informational | D1–D3 fail before the message fix; D1–D4 and all original tests pass after it. | Confirmed | All four regression tests restored; human review still required. |

The existing `docs/ai-review-log.md` retains the original detailed review. Human reviewers should inspect this new PR's diff and logs independently, leave substantive comments, obtain author responses, and approve or request changes. No deployment is part of this cycle.
