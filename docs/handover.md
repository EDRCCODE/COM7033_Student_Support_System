# Submission handover — updated 30 November 2026

## Completed and verified

- Existing Flask application extended from 9d1c5d9; no replacement project.
- Student imported the completion branch into the original checkout, backed up the database with a successful integrity check, added missing tables and created a fictional administrator.
- Original accounts/cases preserved; one newly created disposable note was deliberately deleted during the manual deletion test. The earlier evidence note remained.
- Feature checkpoints: 43401e8, 3f6ac8d, ead529f, 51030c7 and 91a5884. Consult git log for subsequent documentation/publication commits.
- Expanded automated suite: 55 passed, 0 failed, 58 dependency warnings. Actual saved output is evidence/43_note_deletion_regression_tests.txt.
- Manual screenshots 34–47 confirm local checks, note privacy, administration, deletion confirmation/result and audit entry. AI conversation screenshots 49–50 are referenced by the final declaration.
- ZIP from 91a5884 passed its compressed-data integrity check, and its extracted source passed 55 tests using the existing environment (13.51 seconds), as observed in the student's supplied screenshot. This is not a fresh environment installation test.

## Final actions

1. Review these documentation corrections, commit them on assessment/completion and regenerate the source ZIP from that commit. Do not submit the older ZIP as if it includes later changes.
2. Inspect the final ZIP for source, requirements, documentation, tests and evidence. Exclude .env, databases, private backups, virtual environments and Git metadata. Preserve the original database separately.
3. Review code and documentation so the student can explain the design and limitations. No assertion is made that the student's personal review is complete.
4. Obtain explicit approval before merging/pushing; verify the submitted repository version and assessor access afterwards.
5. Submit the repository URL and matching ZIP via Moodle, open/check the uploaded files and retain the submission receipt before 7 December 2026.

The original temporary bundle/import commands were a development workaround and are not required by an assessor. Use README for self-contained fresh setup. Follow security_evaluation.md; no production suitability or assessment grade is guaranteed.


## Later login-security extension

The 30 November login-throttling extension supersedes the previously packaged source. Read README's new setup/security section. Back up before adding login_throttles with init-db; manually verify the generic warning/block; review latest automated output (file 51); commit and build a new ZIP. Prior packaging tests do not establish that the newer ZIP has been verified.

Manual login-throttling check: the student supplied a warning screenshot (evidence/48_login_attempts_temporarily_blocked.png) and reported that the correct password was also rejected during the active restriction. A fresh backup passed integrity_check before additive table setup. Manual expiry/recovery has not yet been observed; automated expiry/persistence checks passed in the 67-test run.
