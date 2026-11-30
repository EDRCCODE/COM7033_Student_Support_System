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

Original suite output: evidence/33_automated_test_results.txt (46 passed on isolated completion checkout). Student-local rerun: screenshot 34 (46 passed, 51 deprecation warnings in 11.33 seconds). Current expanded suite output: evidence/43_note_deletion_regression_tests.txt. File 43 records 55 passed, 0 failed, 58 warnings in 13.44 seconds. The student also verified ZIP integrity and ran the extracted 91a5884 source: 55 passed, 58 warnings in 13.51 seconds, as observed in the supplied screenshot. The existing virtual environment was reused, so fresh dependency installation has not been tested.

Manual browser evidence is saved as screenshots 35–42: administrator dashboard, saved Case 2 note, student case page without note, forbidden direct note access, note audit record, account disabling, login rejection and successful login after reactivation. The student's supplied images substantiate these observations. They are manual checks, not a browser automation suite.

Screenshots 44–47 additionally show styled administration, recent-note deletion confirmation/result, and note_deleted:2 for Actor 3/Case 2.

## Limits

Most automated tests are route/database integration tests; do not label every pytest test a unit test. No automated real-browser end-to-end suite, load testing, independent penetration test, dependency vulnerability scan or formal accessibility audit has been run. Test-suite duration is not HTTP response-time benchmarking. Legacy WTForms tuple-choice deprecation warnings remain. The note deletion policy is tested only with disposable records; existing application notes are not removed by development scripts.


## Login-throttling extension

Actual expanded regression output is in evidence/51_login_throttling_tests.txt. Tests use a controlled UTC clock; no 15-minute sleep is needed. Coverage includes exact fifth-failure block, correct-password denial during blocking, expiry, non-extension by blocked requests, successful reset, source-wide limit across emails, case normalisation, unknown/disabled accounts, CSRF failures, new browser, spoofed forwarding headers, independent sources, application recreation and parallel atomic counter updates. Existing cases and notes are not modified by these tests.

Manual throttling evidence: screenshot 48 shows the generic restriction warning for the fictional test account. The student reported correct-password rejection during that restriction. Manual expiry/recovery remains unobserved; automated expiry tests cover that behaviour.
