# Smart Campus availability checker - code-based track (Practice #12)

Plain JavaScript (ES modules), no runtime dependencies, fictional data only.

## Structure
- `src/data.js` frozen fictional configuration and bookings
- `src/validation.js` parsing and input validation (no booking rules)
- `src/availability.js` deterministic booking rules (overlap, blocked, decision)
- `src/ui.js` presentation (textContent only, no innerHTML), `src/main.js` entry
- `index.html` responsive page (desktop and narrow screens, light and dark)
- `test/` node:test suites: rules and UI (jsdom), cases in `test/cases.js`
- `REQUIREMENTS.md` shared requirement sheet used by both tracks

## Run
```bash
npm ci
npm test          # 28 tests: rules + UI for T1-T8, S1-S2, B1-B3
npm start         # serves http://localhost:8080 (ES modules need http, not file://)
```

## Limitations
No real-browser or visual tests (UI is tested in jsdom), no accessibility audit, fictional data, fixed campus clock (09:00).
