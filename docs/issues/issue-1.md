# Improve validation feedback for duration greater than 120 minutes

## Current behavior
At 11:30 with duration 121 and the room unblocked, the result is `INVALID_DURATION` with the generic message "Duration must be a whole number from 1 to 120 minutes."

## Expected behavior
Show "Booking duration must not exceed 120 minutes." for a numeric duration greater than the configured maximum. Keep the existing decision code, other validation messages, booking rules, fictional data, and interface.

## Steps to reproduce
1. Serve the application locally and open it.
2. Enter start `11:30`, duration `121`, and leave blocked unchecked.
3. Click Check availability and read the feedback.

## Acceptance criteria
- AC2/AC6: 121 is rejected with the exact upper-limit message; the limit comes from configuration.
- AC1–AC5: all existing booking decisions, adjacent intervals, and frozen data remain unchanged.
- Non-numeric and zero durations keep the existing general validation message.
- Existing tests and the linked regression tests pass.

Owner: @1he0den (repository owner; student/team role to be confirmed).
Labels: bug, practice-14.
Status: Open — in progress on `fix/duration-feedback`; implementation will await independent human review.
Related: #2 (regression coverage).
