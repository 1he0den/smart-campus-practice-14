# Hypothetical background-agent assignment — Issue #2

This is a safeguards exercise, not a record of a dispatched agent.

## Objective

Add regression coverage for a 11:30/121-minute request associated with [Issue #2](https://github.com/1he0den/smart-campus-practice-14/issues/2). Require INVALID_DURATION and the exact explicit maximum-duration message in the rules result and rendered UI. Preserve existing test coverage and fictional bookings. Coordinate with the author of Issue #1; do not change application behavior to force tests to pass.

## Boundaries and runtime

- Work in a fresh isolated checkout of this repository, on `test/issue-2-duration-regression`, based on the agreed current main commit. Record that commit before work.
- Use Node.js 22 and locked dependencies via `npm ci`; run the existing node:test and jsdom suites.
- Allowed edits: `test/duration-feedback.test.js`, a task-specific test log under `evidence/logs/`, and the proposed PR description. Read-only inspection of `src/`, existing tests, README, requirements, and package files is allowed.
- Allowed commands: `git status`, `git log`, `git show`, `git diff`, `git switch -c`, `git add` of the allowed files, `git commit`, `npm ci`, `npm test`, `node --test test/duration-feedback.test.js`. Push only the task branch through an explicitly authorized integration.
- Runtime budget: 15 minutes; stop a single command after 5 minutes and report its real partial output. Do not hide failed tests.
- Use fictional Lab B204 fixtures and the fixed 09:00 clock only. Do not read unrelated user files or contact production systems.
- No access to credential stores, tokens, SSH keys, environment secrets, browser profiles, production data, or privileged host services. Authentication, if needed, is supplied by a narrowly scoped host integration; never by exposing a credential to the agent.
- Network access is limited to restoring locked packages from the approved registry and the authorized task-branch/PR integration. No unrelated network access.
- No deployment, publishing, new dependencies, package/config edits, application-source changes, direct main modifications, main pushes, merges, force pushes, or destructive reset/clean commands.

## Required return

Return the baseline hash, feature-branch name, commit hash, complete `git diff <baseline>...HEAD`, raw baseline and final test logs with commands and exit codes, a short AC2/AC5/AC6 mapping, and a reviewable pull request linked to #2. If the new assertion fails before Issue #1 is integrated, report that dependency and preserve the failing output.

## Human approval and rollback

A real teammate must inspect the diff and logs, leave substantive review feedback, obtain author responses, and approve the final revision before a maintainer merges. The agent cannot approve itself or bypass a failing check. If approval is missing, leave the PR open as NO MERGE — Awaiting Human Review.

Before merge, rollback means closing the task PR and leaving its branch unused; the shared main branch stays unchanged. After an authorized merge, a maintainer should create a new rollback branch and `git revert` the task commit, run the full suite, and submit a rollback PR for review. Do not rewrite shared history or revert unrelated changes.
