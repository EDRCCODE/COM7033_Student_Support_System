# Security evaluation — updated 30 November 2026

## Implemented controls

Passwords remain hashed using Werkzeug. Registration always assigns student, ignoring submitted privilege fields. Every privileged route checks the current server-side role. Notes require both staff role and assignment to the requested case. Administrators see accounts and audit metadata rather than case descriptions or note text. Jinja escapes displayed user content.

Flask-WTF CSRF protection now applies globally to POST forms. Cookies are HTTP-only and SameSite=Lax. Authentication reloads active account status from the database for each request, preventing disabled users continuing with existing sessions. Request bodies are limited to 64 KiB. Responses use no-store caching, nosniff, same-origin referrer policy and a CSP restricting resources/forms to the same origin and preventing framing.

Case changes and audit records share one database transaction. Notes are excluded from audit messages. Database errors roll back and return a generic 503 response. Staff assignment still uses the original conditional update; a real two-thread automated test confirms one winner and one rejection on the test SQLite database.

Recent-note deletion requires assigned staff role, note authorship, an open/non-archived case, age no greater than 15 minutes, CSRF and explicit DELETE confirmation. The deletion and metadata-only audit event share a transaction. This prototype correction window is a usability/integrity trade-off requiring institutional approval before deployment; it is not an official retention policy.

## STRIDE review

| Threat | Tested mitigation | Residual risk |
|---|---|---|
| Spoofing | Hashed passwords, bad-password rejection, disabled sessions | No rate limiting, MFA, verification or recovery |
| Tampering | CSRF, role/ownership checks, validated fields | Trusted database operators can edit records |
| Repudiation | Actor, target, action and timestamps, atomic writes | No external append-only audit sink; authentication/read events not audited |
| Information disclosure | Student/staff separation, private notes, escaped output, no-store | SQLite case content/backups are plaintext; stolen files expose content |
| Denial of service | 64 KiB limit tested | No request rate limits or load testing; SQLite write contention remains |
| Privilege escalation | Registration forced to student; admin-only changes; self-change refused | Admin session theft remains serious; concurrent permission edits are not explicitly versioned |

## Evidence and scope

The expanded suite passed 55 tests, 0 failed, with 58 WTForms tuple-choice deprecation warnings in 13.44 seconds; saved output: docs/evidence/43_note_deletion_regression_tests.txt. Source extracted from the 91a5884 ZIP also passed 55 tests in 13.51 seconds using existing dependencies, as observed in the student screenshot. Earlier output in file 33 records the historical 46-test run (11.70 seconds, 51 warnings). Direct dependencies are pinned to the locally installed versions, not independently scanned or certified as current. The original output files are retained unchanged. Earlier run: 27 passed/1 failed because notes returned 200 on missing CSRF rather than rejecting at the request layer; global CSRF protection corrected that and subsequent runs passed. An initial collection attempt imported the wrong checkout and ran no tests.

This is not a penetration test or a declaration of production security. The agent initially could not run a local listening server or capture browser evidence. The student subsequently performed the browser walkthrough: screenshots 34–47 show actual tests, note privacy, administrative controls, note deletion and audit records. This is manual evidence, not automated browser end-to-end coverage. Existing screenshots 01–32 document earlier stages.

## Deployment requirements

Before real data: use a managed HTTPS server/proxy; set SESSION_COOKIE_SECURE=True; keep the secret outside Git; restrict filesystem access and use encrypted storage/backups; agree actual retention/deletion rules; add shared rate limits and security monitoring; perform dependency review, accessibility testing and load testing. Do not use Flask's development server publicly. Do not claim UK GDPR compliance from this prototype alone.
