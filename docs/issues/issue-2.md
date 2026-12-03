# Add regression test for 121-minute booking requests

## Problem
The existing T5 rules and UI tests assert rejection but do not verify the exact visible message. A regression could silently restore generic feedback.

## Expected test behavior
Assert that a request at 11:30 for 121 minutes returns `available: false`, `INVALID_DURATION`, and "Booking duration must not exceed 120 minutes." Assert the full visible UI text and warning state after clicking the real button. Preserve 0/120 boundary, overlap, blocked, adjacent interval, future/past start, and data-preservation coverage.

## Acceptance criteria
- The new rules and UI regression assertions fail on the baseline and pass with the fix.
- The upper limit is configuration-driven, with a focused alternate-limit test.
- Existing tests are unchanged and pass; no dependencies are added.
- Record commands, genuine failing and passing output, and the AC2/AC5/AC6 mapping.

Owner: @1he0den (repository owner; student/team role to be confirmed).
Labels: testing, practice-14.
Status: Open — in progress on `fix/duration-feedback`; awaiting independent human review after implementation.
Related: #1 (validation feedback).
