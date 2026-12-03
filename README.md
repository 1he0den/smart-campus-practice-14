# Smart Campus Room Availability Checker — Practice #14

Plain JavaScript (ES modules), no runtime dependencies, fictional data only.

Continues [the existing code-based project](https://github.com/1he0den/smart-campus-code-based-track) with its full Git history. Checks Lab B204 availability without creating bookings. The campus clock is fixed at 09:00; bookings run from 10:00–11:00 and 13:00–14:00. Maximum duration is 120 minutes, overlapping and blocked requests are unavailable, and adjacent intervals are allowed.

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
npm test          # all rules and UI tests, including duration feedback regression
python -m http.server 8080 --bind 127.0.0.1
```

Open http://localhost:8080. Node.js 22 and Python 3 are required; Node 22.23.2 and npm 11.7.0 were used for this assignment. `npm start` uses the original `python3` command, which works where that executable is available; use `python` as above on Windows. ES modules require HTTP, not file://. Stop the server with Ctrl+C. There is no build, lint, or typecheck script in this plain JavaScript project.

## Collaboration and submission

The setup baseline is on `main`; implementation and evidence are on `fix/duration-feedback`. Human approval and passing tests are required before merging. See [the practice report](docs/practice-report.md), [test results](docs/test-results.md), and [evidence matrix](docs/evidence-matrix.md). The source checkout is the project export; no ZIP or WinRAR archive is required.

## Limitations
Fictional data and fixed campus clock (09:00); no authentication, persistence, or production service. Automated UI tests use jsdom; genuine browser screenshots and checks for this assignment are recorded separately in `evidence/`. No accessibility audit has been performed.
