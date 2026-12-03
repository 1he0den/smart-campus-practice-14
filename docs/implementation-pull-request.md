## Problem and resulting behavior
A 121-minute request was correctly rejected but only showed the general 1–120 range message. It now displays "Booking duration must not exceed 120 minutes." The maximum is read from configuration. Booking decisions, fixture data, interface, and dependencies are unchanged.

## Changes
- src/validation.js: separate above-maximum feedback from malformed/nonpositive duration feedback.
- test/duration-feedback.test.js: exact engine/UI messages, corrected-input reset, configurable maximum, and unchanged general feedback.

Closes #1. Closes #2.

## Validation and evidence
- Baseline: 28 passed, 0 failed.
- New assertions before the fix: 29 passed and 3 failed as expected.
- Final: 32 passed, 0 failed.
- 288 request combinations compared against baseline: decisions and data unchanged.
- Genuine Chrome desktop/mobile before/after captures are in [the evidence branch](https://github.com/1he0den/smart-campus-practice-14/tree/docs/practice14-submission/evidence).
- [Raw logs](https://github.com/1he0den/smart-campus-practice-14/tree/docs/practice14-submission/evidence/logs), [test table](https://github.com/1he0den/smart-campus-practice-14/blob/docs/practice14-submission/docs/test-results.md), [before screenshot](https://github.com/1he0den/smart-campus-practice-14/blob/docs/practice14-submission/evidence/screenshots/validation-before-desktop.png), [after screenshot](https://github.com/1he0den/smart-campus-practice-14/blob/docs/practice14-submission/evidence/screenshots/validation-after-desktop.png).

## Risks
Only the upper-limit message changes. Other invalid-duration messages and validation precedence remain unchanged. There are no new dependencies, production systems, or deployments.

## Actual review and merge state
This PR was merged by 1he0den at 2026-12-03 09:25:04 UTC, merge commit f72e128c4772e16e14ccc137ce46c42790878601. There is no recorded human approval or human review conversation. The only review is a Copilot quota notice, not a completed code review. The safe-merge gate was therefore not satisfied. No approval is fabricated.

Remaining report/evidence and independent review are tracked in [PR #4](https://github.com/1he0den/smart-campus-practice-14/pull/4). Review was requested there from rauantuken06 and KozhabergenovNurzhan.

## Human review checklist
- [ ] Independently check correctness, security, readability, and maintainability.
- [ ] Independently run the full tests and inspect raw evidence.
- [ ] Leave at least two substantive questions/comments; author responds.
- [ ] Record the actual human decision. Later review cannot be represented as approval before this merge.

Baseline: d6d5994970248bbf9241dd5f509132b750922ee0. Implementation: ab47d8ce113be90fe0933ee1b5d131435bf013ab.
