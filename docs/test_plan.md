# Test plan and report

## Method

Use pytest and Flask's test client against new temporary SQLite databases populated with fictional users. Test success paths and adversarial requests. Keep CSRF enabled: retrieve real form tokens and test missing/forged tokens separately. Never use live student records for automated mutation or deletion tests.

| Test group | Business/security objective |
|---|---|
| Registration/authentication/logout | Valid accounts, hashes, forced student role, rejection, POST-only logout |
| Role dashboards and ownership | Student isolation, staff assignment boundaries and admin separation |
| Case creation/status | Six categories, four statuses, invalid fields rejected |
| Assignment concurrency | Two simultaneous claims yield one success and one rejection |
| Notes | Confidentiality, escaping, validation and audit metadata |
| Administrator | Permission updates, self-change guard, disabled sessions and role integrity |
| Archive | Closed/old eligibility, preserved records, blocked staff modifications |
| Deletion | Own recent note only; confirmation; role/author/case/age/closed/archive checks |
| CSRF/headers/size | Forged or absent tokens, no-store, CSP and oversized request rejection |
| Failure/recovery | Transaction rollback and SQLite backup/restore integrity |

## Evidence

Original suite output: evidence/33_automated_test_results.txt (46 passed on isolated completion checkout). Student-local rerun: screenshot 34 (46 passed, 51 deprecation warnings in 11.33 seconds). Current expanded suite output: evidence/43_note_deletion_regression_tests.txt. Do not assume a result from a planned test; read its actual output.

Manual browser evidence is saved as screenshots 35–42: administrator dashboard, saved Case 2 note, student case page without note, forbidden direct note access, note audit record, account disabling, login rejection and successful login after reactivation. The student's supplied images substantiate these observations. They are manual checks, not a browser automation suite.

## Limits

Most automated tests are route/database integration tests; do not label every pytest test a unit test. No automated real-browser end-to-end suite, load testing, independent penetration test, dependency vulnerability scan or formal accessibility audit has been run. Test-suite duration is not HTTP response-time benchmarking. Legacy WTForms tuple-choice deprecation warnings remain. The note deletion policy is tested only with disposable records; existing application notes are not removed by development scripts.
