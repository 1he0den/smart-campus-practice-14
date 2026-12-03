# AI-Driven Software Engineering — Practice #14

Submitting student / repository owner: [Full name], [Student ID]

Class: Thursday, 2 PM (Asia/Qyzylorda)

Named team members: Rauan Tuken (24B032069, rauantuken06); Nurzhan Kozhabergenov (24B050485, KozhabergenovNurzhan)

Date: 3 December 2026

## 1. Introduction

This practice continues the Smart Campus Room Availability Checker from the previous code-based assignment. A small validation-feedback change was used to exercise repository setup, issue tracking, regression testing, pull requests, review, and evidence collection.

## 2. Practice objectives

Preserve the existing application and Git history; explain the 120-minute duration limit clearly; prove that booking decisions and fictional data remain unchanged; and document the actual collaboration workflow, including any incomplete review gates.

## 3. Project overview

The application uses plain JavaScript ES modules and a responsive HTML page. It has no runtime dependencies. Node's test runner and jsdom provide automated rules and UI tests. Lab B204 has fictional bookings for Robotics Team at 10:00–11:00 and Physics Lab at 13:00–14:00. Its campus clock is fixed at 09:00. The tool checks availability and does not save bookings.

## 4. Repository setup

The original repository was cloned with its complete three-commit history. Its latest HEAD was `e81d0396227659954a235e5ba671ec6fa6eda645`, verified against the remote before work. A separate public repository was created at https://github.com/1he0den/smart-campus-practice-14. The original remote repository was not modified. Locally, its push URL was blocked as an additional safeguard.

README setup instructions and .gitignore were updated in baseline commit `d6d5994970248bbf9241dd5f509132b750922ee0`. Dependencies were restored with npm ci; no package or lockfile changes were made. The local source checkout is the project export, with no ZIP or WinRAR archive.

## 5. Issue tracking

[Issue #1](https://github.com/1he0den/smart-campus-practice-14/issues/1) describes the generic excessive-duration feedback and the explicit replacement. [Issue #2](https://github.com/1he0den/smart-campus-practice-14/issues/2) describes the missing exact-message regression assertions. Both were created before application edits, assigned to repository owner `1he0den`, labelled, and linked to each other. The issue list serves as the tracking view. Student/team authorship still needs confirmation from the participants. Both issues were automatically closed by the merge of PR #3.

## 6. Branching and implementation

The change was committed on `fix/duration-feedback` as `ab47d8ce113be90fe0933ee1b5d131435bf013ab`, referencing both issues. In src/validation.js, an above-maximum duration now returns “Booking duration must not exceed 120 minutes.” The value is read from configuration. Null, malformed, and nonpositive duration handling is preserved. Only this application module and a new focused test file changed; the interface, booking engine, fixtures, and dependencies stayed unchanged.

## 7. Testing methodology

The existing suite ran before the change. New rules and UI assertions were then run against the original behavior to verify that they detected the feedback gap. After the fix, the full suite was rerun. A differential utility compared 288 combinations against the exact baseline and checked protected files and frozen booking data. Installed Playwright and Chrome captured the genuine application before and after at desktop and mobile widths.

## 8. Expected and observed test results

Baseline: 28 passed, 0 failed. New assertions before the fix: 29 passed and 3 failed as expected. After the fix: 32 passed, 0 failed. The 288-request comparison preserved every availability boolean, reason code, and title; only the intended upper-limit message differed. Duration 0, 120 and 121; past/future starts; overlap; blocked rooms; adjacent intervals; midnight boundaries; and unchanged bookings were covered. Full inputs, expected and observed results, AC mappings, commands, and raw logs are in [test-results.md](test-results.md).

## 9. Pull request

[PR #3](https://github.com/1he0den/smart-campus-practice-14/pull/3) proposed `fix/duration-feedback` into main, linked both issues, and described the problem, changed files, tests, risks, and review checklist. It was merged externally while report preparation was paused. Remaining report and evidence work is submitted on `docs/practice14-submission` through [PR #4](https://github.com/1he0den/smart-campus-practice-14/pull/4); this does not change application behavior. GitHub accepted review requests to rauantuken06 and KozhabergenovNurzhan after both became repository collaborators.

## 10. Human code review

No genuine human review comments or APPROVED review were present when the PR state was inspected. The only review was a Copilot bot notice that it could not review because of insufficient quota. The user reported inviting teammates; invitation acceptance and actual contributions are not asserted. [human-review-checklist.md](human-review-checklist.md) provides correctness, security, readability, maintainability, and regression checks, plus three implementation-specific questions. A real teammate still needs to perform and record an independent review.

## 11. AI-agent review

A read-only review applied security, performance, and test perspectives to the actual application diff. Findings include file/line evidence, verification, severity, classification, and resolution in [ai-review-log.md](ai-review-log.md). The original weak feedback assertions were confirmed and addressed by exact engine/UI tests. The suspected validation bypass was unsupported by the code and baseline comparison. The three roles were simulated by one assistant, not independent human reviewers.

## 12. Background-agent safeguards

[background-agent-task.md](background-agent-task.md) defines a hypothetical bounded Issue #2 task. It restricts files and commands, uses fictional data in an isolated branch, forbids secrets, production access, deployment and main merges, and requires a diff, raw test logs, PR, human approval, and a reversible rollback procedure. No background agent was actually dispatched.

## 13. Evidence matrix

[evidence-matrix.md](evidence-matrix.md) links the two issues, feature branch, baseline and implementation commits, PR #3, review status, tests, screenshots, and actual merge state. Source and raw logs are included in the repository. Historical screenshots inherited under `sreenshots/` remain preserved and are not presented as new Practice #14 evidence.

## 14. Merge status

Actual implementation status: MERGED, with merge commit `f72e128c4772e16e14ccc137ce46c42790878601`. GitHub records `1he0den` as the merging account at 09:25:04 UTC on 3 December 2026 (14:25:04 Asia/Qyzylorda). The assistant did not execute the merge. GitHub shows no prior human approval. Therefore the assignment's safe-merge gate was not satisfied, even though tests passed. Later review cannot be represented as approval that preceded this merge. The documentation PR remains subject to independent review and must not be automatically merged.

The final delivery snapshot is identified by the `practice14-submission` tag and the current documentation PR head. Its literal hash is recorded in the delivery references accompanying the checkout and in the PR description; a commit cannot contain its own hash.

## 15. Screenshots

Genuine screenshots are stored in [evidence/screenshots](../evidence/screenshots/). They cover the running application, desktop/mobile validation before and after, real repository and issue pages, baseline commit, feature branch, raw test logs, PR description, actual diff, AI review log, Git history, and actual merged status. Browser views of raw logs are labelled as such, not described as terminal screenshots. No human approval screenshot exists because no human approval has been recorded. The screenshot inventory and capture outcomes are in the evidence matrix and browser capture log. The report is exported as PDF using ReportLab and as DOCX using standard Office Open XML; source and exporters are retained.

## 16. Reflection

The red-before-green tests showed why checking only a nonempty message was insufficient: the original behavior passed all 28 tests while still giving generic feedback. Comparing exact baseline decisions reduced the risk of changing booking behavior. The early external merge also showed that writing a review checklist does not enforce it; teams must wait for an actual independent approval before merging. This workflow exception must remain visible in the submission.

## 17. Conclusion

The requested feedback improvement is implemented with four additional focused tests, preserved source history, unchanged booking rules and fixtures, and reproducible evidence. Human review and student/team submission details remain incomplete. The implementation was merged without the required recorded approval; this is disclosed as a process failure rather than presented as a completed safe-merge task.

## 18. AI tool and actual contributions

Tool: OpenAI Codex. Session instructions identify the agent as based on GPT-6; exact runtime snapshot and client version are unavailable. Codex performed repository inspection, the focused implementation, tests, simulated review, evidence utilities, and report drafting under user direction. The repository owner merged PR #3 according to GitHub's recorded actor.

Rauan Tuken is assigned independent validation and regression-test review. Nurzhan Kozhabergenov is assigned booking-preservation and submission-evidence review. Their names, IDs, usernames, and class time were supplied by the user; these assigned responsibilities are not claims that the reviews have already happened. Actual test runs, comments, responses, and review decisions must be recorded after completion. The submitting student's identity and relationship to account 1he0den still require confirmation. No human review, identity, or approval has been fabricated.
