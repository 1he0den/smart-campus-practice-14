# Shared requirements sheet (code-based and low-code)

**User story.** As a student, I want to choose a future start time and a duration for the fictional room Lab B204 so that I immediately see whether it is Available or Unavailable and why.

## Inputs
| Input | Type | Rule |
|---|---|---|
| Start time | text HH:MM | 00:00-23:59 |
| Duration | whole minutes | 1-120 |
| Room status | blocked flag | on / off |
| Existing bookings | fixed fictional list | 10:00-11:00 Robotics Team; 13:00-14:00 Physics Lab |
| Campus clock | fixed | 09:00 |

## Outputs
Availability boolean, reason code (AVAILABLE, OVERLAP, BLOCKED, INVALID_START, INVALID_DURATION, PAST_START) and a visible message.

## Acceptance criteria
- AC1 Start time must be in the future (after 09:00).
- AC2 Duration greater than zero and at most 120 minutes.
- AC3 Overlapping bookings are unavailable (touching endpoints are allowed).
- AC4 A blocked room is unavailable.
- AC5 A clear decision is shown and existing bookings are not changed.
- AC6 Invalid input gives an understandable message.

## Shared tests (identical in both solutions)
| ID | Input (start, duration, blocked) | Expected |
|---|---|---|
| T1 | 11:30, 60, off | Available |
| T2 | 10:30, 60, off | Unavailable, overlap with Robotics Team |
| T3 | 11:30, 60, on | Unavailable, blocked |
| T4 | 11:30, 0, off | Validation error (duration) |
| T5 | 11:30, 121, off | Validation error (duration) |
| T6 | 08:00, 60, off | Validation error (past start) |
| T7 | 11:00, 120, off | Available (adjacent to both bookings) |
| T8 | after T1-T7 | Booking list unchanged |

Extra checks (code-based suite): S1 script text as start time; S2 duration "60abc"; B1 start equals 09:00; B2 ends exactly at 24:00; B3 ends after 24:00.

Out of scope: login, payments, real data, database, the Practice #11 explanation feature.
