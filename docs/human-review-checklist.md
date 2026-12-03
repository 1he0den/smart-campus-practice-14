# Independent human review checklist

Implementation: [PR #3](https://github.com/1he0den/smart-campus-practice-14/pull/3). Actual state: merged by `1he0den`, without a recorded human review approval. The sole recorded review is a Copilot quota notice. No human comments or approvals are claimed.

The source was already merged when evidence preparation resumed. A subsequent review can assess the code and remaining documentation, but cannot retroactively satisfy the requirement for approval before that merge. Record this exception honestly and ask the instructor how to address it if necessary.

Assigned reviewers: Rauan Tuken (`rauantuken06`) for validation/tests and Nurzhan Kozhabergenov (`KozhabergenovNurzhan`) for booking preservation/evidence. Review date: [actual date]. Final reviewed commit: [actual hash]. Decision and reasoning: [actual human response]. These are assigned tasks; completed review is not yet recorded.

- [ ] Correctness: 121 is rejected with the explicit upper-limit message; 0 and malformed inputs retain their original message.
- [ ] Correctness: 120 minutes is allowed when otherwise valid; future-time, blocked-room, overlap and midnight rules are preserved.
- [ ] Security: no secrets or privileged operations; input is not interpreted as code or markup.
- [ ] Readability: validation guards and exact-message tests are understandable.
- [ ] Maintainability: maximum comes from configuration; no unnecessary dependencies or architecture changes.
- [ ] Regression coverage: independently run `npm ci`, `npm test`, and `node docs/scripts/verify-preservation.mjs`; inspect actual output.
- [ ] Evidence: compare the before/after screenshots with the source and raw logs; check the report against GitHub's actual review and merge state.
- [ ] Leave at least two substantive code comments/questions and let the author respond.
- [ ] Review the final documentation PR revision, then submit Approve or Request changes through GitHub. The author must not self-approve.

## Questions for the reviewer

1. Do the separate null/nonpositive and above-maximum guards preserve validation precedence for a request that is both in the past and longer than 120 minutes? Which existing behavior should the UI show first?
2. Does D2 verify the complete visible message and correction flow, or could stale invalid feedback remain after changing 121 to 60? Are the result code, warning state, and unchanged booking table sufficiently checked?
3. Does the alternate maximum test prevent a hard-coded 120-minute string, while T7 still proves that the real 120-minute maximum is accepted at adjacent endpoints?

These are prepared prompts, not comments attributed to a teammate. Actual reviewer comments, author responses, independent test output, and decisions must be captured from GitHub after they occur.
