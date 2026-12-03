# Test results

Execution date: 3 December 2026 (Asia/Qyzylorda). Node 22.23.2, npm 11.7.0, Python 3.14.0. The application uses a fixed fictional clock of 09:00, independently of the real date.

## Commands and actual outcomes

| Stage | Command | Observed result | Exit code | Evidence |
|---|---|---|---|---|
| Install locked dependencies | `npm ci` | 28 packages installed; 29 audited; 0 vulnerabilities | 0 | [install.txt](../evidence/logs/install.txt) |
| Unmodified baseline | `npm test` | 28 passed; 0 failed | 0 | [baseline-tests.txt](../evidence/logs/baseline-tests.txt) |
| New assertions before fix | `npm test` | 29 passed; 3 failed (D1, D2, D3) | 1 | [regression-before-fix.txt](../evidence/logs/regression-before-fix.txt) |
| After implementation | `npm test` | 32 passed; 0 failed | 0 | [final-tests.txt](../evidence/logs/final-tests.txt) |
| Preserve baseline behavior | `node docs/scripts/verify-preservation.mjs` | 288 requests compared; decisions and frozen data unchanged | 0 | [preservation.txt](../evidence/logs/preservation.txt) |
| Runtime dependency audit | `npm audit --omit=dev` | 0 vulnerabilities | 0 | [runtime-audit.txt](../evidence/logs/runtime-audit.txt) |

The expected failures demonstrate that the new assertions detect the original generic message. They are retained as evidence, not described as a passing run. Logs use UTF-8 and normalized line endings without changing their output text. TAP assertion diagnostics include indentation-only lines; .gitattributes preserves those lines by excluding that raw failing-output file from whitespace checking. PDF/DOCX reports are marked binary. The original 28 tests were not edited or removed. There are no build, lint, or typecheck commands in this project's package.json; React/Vite checks from an unrelated parent-directory instruction file do not apply to this plain JavaScript application.

## Expected and observed scenarios

Unless stated otherwise, room Lab B204 is unblocked, the start is 11:30, the clock is 09:00, and duration is 60 minutes. T1–T7, S1–S2 and B1–B3 run in both the rules and UI suites; T8 has separate rules and UI preservation tests.

| Test ID | Scenario | Input | Expected result | Observed result | Status | AC |
|---|---|---|---|---|---|---|
| T1 | Future free interval | 11:30, 60, off | Available | AVAILABLE; available true; UI success | Pass | AC1, AC5 |
| T2 | Real overlap | 10:30, 60, off | Unavailable | OVERLAP; unavailable; UI error | Pass | AC3 |
| T3 | Blocked room | 11:30, 60, on | Unavailable | BLOCKED; unavailable; UI error | Pass | AC4 |
| T4 | Zero duration | 11:30, 0, off | Invalid duration | INVALID_DURATION; UI warning | Pass | AC2, AC6 |
| T5 | Excessive duration | 11:30, 121, off | Invalid duration | INVALID_DURATION; UI warning | Pass | AC2, AC6 |
| T6 | Past start | 08:00, 60, off | Reject start | PAST_START; UI warning | Pass | AC1, AC6 |
| T7 | Maximum duration; adjacent at both ends | 11:00, 120, off | Available | AVAILABLE; UI success | Pass | AC2, AC3 |
| T8 | Preserve existing bookings | Run all shared cases | Frozen data and rendered rows unchanged | JSON and table comparisons equal; two rows preserved | Pass | AC5 |
| S1 | Script input | Start `<script>alert(1)</script>` | Reject; no injected markup | INVALID_START; no result script/image elements | Pass | AC6 |
| S2 | Partially numeric input | Duration `60abc` | Reject | INVALID_DURATION | Pass | AC2, AC6 |
| B1 | Start equals clock | 09:00, 60 | Reject | PAST_START | Pass | AC1 |
| B2 | End at midnight | 23:30, 30 | Available | AVAILABLE | Pass | AC5 |
| B3 | End after midnight | 23:30, 31 | Reject | INVALID_DURATION | Pass | AC6 |
| D1 | Exact engine feedback | 11:30, 121 | Reject with explicit maximum | Exact result object: false, INVALID_DURATION, Invalid input, Booking duration must not exceed 120 minutes. | Pass | AC2, AC6 |
| D2 | Visible message and correction | 121; change to 60; click again | Exact warning; reset; Available; unchanged bookings | All text, code, class, reset and table assertions pass | Pass | AC5, AC6 |
| D3 | Configurable maximum | maxMinutes 60, duration 61 | Message refers to 60 | Booking duration must not exceed 60 minutes. | Pass | AC2, AC6 |
| D4 | Other invalid durations | 0, -1, empty, 60abc, 120.5 | Preserve original message | Duration must be a whole number from 1 to 120 minutes. | Pass | AC2, AC6 |
| UI reset | Avoid stale decision | Change duration after checking | Clear result code | Empty data-code | Pass | AC5, AC6 |

## Browser checks

Installed Playwright controlled real Chrome. At 1280×850 and 375×812, the button and feedback remained visible and the page had no horizontal overflow. The before message was the generic range message; the after message was exactly `Invalid input: Booking duration must not exceed 120 minutes.` A 11:00/120 request remained Available with two existing booking rows.

See [browser-before.json](../evidence/logs/browser-before.json), [browser-after.json](../evidence/logs/browser-after.json), and [screenshots](../evidence/screenshots/). These are focused browser checks, not a full accessibility audit or a cross-browser compatibility claim.

To repeat the after capture, start the local server from the repository root, then run `python docs/scripts/capture-browser.py after` in another terminal. This optional evidence utility requires the separately installed Python Playwright package and Chrome; neither is an application dependency. The before capture requires the unmodified baseline source; do not run `before` against the fixed code.
