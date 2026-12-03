# Before submission

1. Review the final revision of [PR #4](https://github.com/1he0den/smart-campus-practice-14/pull/4). Review requests were accepted by GitHub for `rauantuken06` and `KozhabergenovNurzhan`. This does not mean that either person has completed a review.
2. Each participant completes the assigned checks in [human-review-checklist.md](human-review-checklist.md). Run the commands independently and retain the genuine output:

   ```sh
   git clone --branch docs/practice14-submission https://github.com/1he0den/smart-campus-practice-14.git
   cd smart-campus-practice-14
   npm ci
   npm test
   node docs/scripts/verify-preservation.mjs
   ```

   Expected current result: 32 passing tests and 288 unchanged decision comparisons. Report actual differences instead of copying this expected result as a new test run.

3. Leave at least two substantive review questions/comments based on the actual implementation and evidence. The author must answer them and address any verified issue. Record actual review dates, decisions, test output, and contribution links. A real reviewer uses Approve or Request changes; the author does not self-approve.
4. Fill the submitting student's full name and ID and confirm the roster in practice-report.md and submission-email.md. Current supplied members are Rauan Tuken (24B032069) and Nurzhan Kozhabergenov (24B050485); class Thursday, 2 PM. Assigned responsibilities must be replaced or supplemented with actual completed contributions.
5. PR #3 was already merged without recorded prior human approval. Keep this exception visible. Ask the instructor how to address it if required; a later review cannot be backdated. Do not claim the safe-merge requirement was completed.
6. After any documentation changes, regenerate PDF/DOCX with `python docs/scripts/export-report.py` using installed ReportLab and recheck links. After source changes, rerun all tests. Reviewers must inspect the final revision before a maintainer merges PR #4.
7. After a genuine approval, resolve remaining comments and decide whether to merge the documentation PR. Capture the actual conversation and final state. Do not deploy through a new workflow; no existing hosting configuration was found. The local demo uses `python -m http.server 8080 --bind 127.0.0.1` and is not a public live URL.
8. Check public access to the source, report, screenshots, issues, PRs, and final commit references. The `practice14-submission` tag identifies the prepared snapshot; later edits require a new clearly identified snapshot rather than silently moving that tag.
9. Use the full source checkout as the project export. Include the report and genuine screenshots; do not create ZIP/WinRAR archives or use OneDrive links.
10. Complete and manually send [submission-email.md](submission-email.md) to b.azimkhanov@kbtu.kz. No email has been sent automatically.
