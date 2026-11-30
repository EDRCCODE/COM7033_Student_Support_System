# COM7033 Student Support System

Leeds Trinity University secure software development assessment prototype, built with Python, Flask, SQLAlchemy and SQLite. Students submit and track support requests, assigned staff manage cases and confidential notes, and administrators manage account access and audit records. The application continues the original project from commit `9d1c5d9`.

## Fresh setup from the submitted ZIP or repository

Extract the ZIP or clone the repository, then open the project folder in a terminal. The submitted source excludes passwords, .env, database files, private backups and the virtual environment. Fresh setup therefore starts with an empty database and requires you to create fictional demonstration accounts. Do not copy real student records into the prototype.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The recorded test environment uses Python 3.15. A clean dependency installation on another operating system or Python version has not been verified.

Create a local `.env` containing `SECRET_KEY=<a new randomly generated key>`. Generate the value using `python -c 'import secrets; print(secrets.token_hex(32))'`. Keep the key private and do not commit the file. Then:

```sh
python -m flask --app run init-db
python -m flask --app run create-admin admin@example.com
python run.py
```

The administrator command asks privately for a password of 12–128 characters and its confirmation. Use a new fictional email if that account already exists. No administrator password is supplied in the submission.

Open http://127.0.0.1:5000/ or http://127.0.0.1:5000/login while the server is running. This address is local to your computer, not a publicly hosted website. Leave the server terminal running; use another terminal for commands. Stop the server with Control+C. Restart after Python source changes; debug mode is disabled.

## Updating an existing installation

Stop the application and make a private SQLite backup before running `init-db`; see docs/backup_recovery.md. The command creates missing tables and preserves existing rows. It is not a general migration tool and does not alter existing column definitions. The database location is `instance/student_support.db`. Never commit this file or backups. Do not recreate an existing administrator unnecessarily.

## Demonstrate the workflows

1. Register two fictional students using separate email addresses. Registration always assigns the student role. Each student can submit any of six support categories and view only their own cases, including ID, submission/update dates and status.
2. Register a third fictional account without submitting cases. Log in as administrator and promote that account to Staff. Role changes are refused for accounts with owned or assigned cases to preserve relationships.
3. Log in as staff, claim an unassigned case and update its status: New, In Progress, Awaiting Student or Closed. Staff view full details only for assigned cases; the unassigned queue exposes limited metadata.
4. On an assigned case, add confidential notes. Students, other staff and administrators cannot access these notes. To demonstrate deletion, create a separate disposable note on an open case: its author may delete it within 15 minutes through a confirmation page requiring DELETE. The case, other notes and metadata-only audit records remain. Closed/archived cases and older notes are protected.
5. Administrators can disable/reactivate accounts, review the latest 100 audit records and archive eligible closed cases. Their role alone does not grant access to case descriptions or notes. Administrators cannot change their own account through the dashboard. A disabled user's existing session is refused on its next protected request.
6. Archiving requires Closed status and no case update for at least 365 days. It preserves records, removes the case from the staff work queue and blocks staff changes. Students can still view their own history. This is a prototype retention rule requiring institutional review, not a legal retention period.

## Repeatable tests and evidence

```sh
python -m pytest tests -q
```

Tests use fictional users and temporary SQLite databases, not the working database. Historical expanded output: **55 passed, 0 failed**, 58 WTForms deprecation warnings, 13.44 seconds (docs/evidence/43_note_deletion_regression_tests.txt). The login-throttling extension has a newer full-suite result in docs/evidence/51_login_throttling_tests.txt; this supersedes earlier test counts. The student also tested source extracted from the ZIP of commit 91a5884: **55 passed**, 58 warnings in 13.51 seconds, using the existing virtual environment; that result was observed in the supplied terminal screenshot. It does not verify a fresh dependency installation. Suite duration is not an HTTP performance benchmark. Earlier 46-test results are historical evidence, not the current test count.

Manual screenshots 34–47 show local tests and browser checks. Conversation screenshots 49–50 document AI assistance; file 48 separately records the login-throttling warning. See docs/ai_use_statement.md for the declaration and reference. No screenshot or test result has been reconstructed.

## Documentation and submission

- docs/requirements.md: business, functional, security and data requirements.
- docs/project_plan.md: milestones, resources and project risks.
- docs/architecture.md and docs/database_design.md: architecture, trust boundaries and schema decisions.
- docs/stride_threat_model.md: threats and planned controls; read alongside the implemented-control review.
- docs/test_plan.md and docs/evidence: test method, actual results and manual evidence.
- docs/security_evaluation.md and docs/backup_recovery.md: limitations, deployment considerations and recovery.
- docs/development_log.md: chronological work and evidence, including historical pending items.
- docs/demo_guide.md: demonstration steps; docs/assessment_status.md: current traceability and submission checklist.

The official brief requires a GitHub repository URL and a ZIP of the complete artefact via Moodle by **7 December 2026**. No separate report word count appears in the supplied brief/scenario. Confirm assessor access to the submitted GitHub version and inspect the final ZIP. A documentation revision after packaging requires a new ZIP; the earlier 91a5884 ZIP does not include later documentation edits. Publication/merge and Moodle submission remain separate actions requiring the student's approval/action.

## Security limits

This is a local prototype, not a service for real student data. Passwords are hashed, but case/notes/database backups are not encrypted at rest. Production HTTPS, MFA, recovery, tamper-proof audit storage, explicit SQLite foreign-key enforcement and physical database separation are not implemented. Student profile fields remain proposed design only. No independent penetration test, vulnerability scan, automated real-browser end-to-end suite, load test or formal accessibility audit was performed. See security_evaluation.md for residual risks and trade-offs.


## Automatic protection against repeated wrong passwords

The login extension adds a new login_throttles table. **Stop the server, back up an existing database and run `python -m flask --app run init-db` before restarting.** Existing tables/records are not replaced. Development tests did not initialise the live database.

Five failed logins for the same normalised email and connection address within 15 minutes block that pair for 15 minutes. Thirty failures from one connection across emails block login attempts from that connection. The fifth/thirtieth failure returns HTTP 429 with a generic warning and a Retry-After header; even a correct password cannot bypass an active restriction. Blocked requests do not extend the period. Successful login resets the pair's failure counter, but not the shared connection failure budget. Unknown and disabled accounts follow the same policy.

Counters are persisted in SQLite and updated atomically, so new browser cookies and restarting Flask do not clear a block. Email/IP combinations are stored as keyed HMAC digests, not plaintext identifiers. Passwords are never stored in counters/audit entries. Expired records are removed opportunistically on subsequent failed logins, not by a guaranteed deletion schedule. Changing SECRET_KEY resets effective bucket identities and is not a normal unblock process.

This is **source-based throttling, not a global account lock**: the same account can still authenticate from another unblocked connection. This reduces attacker-induced account lockout. Shared campus/NAT addresses may affect multiple legitimate users; distributed attackers remain a risk. Flask uses REMOTE_ADDR and does not trust X-Forwarded-For by default. A production proxy needs an explicitly trusted configuration; otherwise its shared address can throttle everyone. The counters require SQLite; production scaling needs a reviewed shared limiter and monitoring. Full request-rate limiting, MFA, HTTPS and encrypted case storage remain deployment improvements. The ZIP from da7c57b predates this feature and must be rebuilt after commit/verification.
