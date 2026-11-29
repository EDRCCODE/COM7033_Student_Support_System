# COM7033 Student Support System

Leeds Trinity University secure software development prototype. Continues commit `9d1c5d9`; Flask, SQLAlchemy and SQLite are retained.

## Start safely

Use fictional records only. The original checkout and its database were not changed by this completion work. Changes are on branch `assessment/completion` in `/tmp/com7033-completion` because the original `.git` directory is read-only to the agent. Do not rely on `/tmp` as permanent storage: import the supplied Git bundle into your original checkout using the handover below.

On your Mac, after reviewing the changes, from the original project folder:

```sh
git fetch /tmp/com7033-completion.bundle assessment/completion:assessment/completion
git switch assessment/completion
```

These commands create/switch the local feature branch; they do not merge or push main. Check `git status` first and preserve any new work. The bundle contains the feature branch and its existing history, without local databases or environment files.

Use the existing environment, or create a new one:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create your local `.env` with a randomly generated `SECRET_KEY`. Generate a key with `python -c 'import secrets; print(secrets.token_hex(32))'`, then put it in `.env` as `SECRET_KEY=<generated value>`. Do not share or commit it. No real key is supplied in this repository.

**Before initialising an existing database**, stop the application and make a private backup using the procedure in `docs/backup_recovery.md`. Then:

```sh
python -m flask --app run init-db
python -m flask --app run create-admin your-admin@example.com
python run.py
```

The administrator command asks for a new password privately (12–128 characters). It creates a new account; it does not promote an existing one. `init-db` adds missing tables, without replacing existing tables or rows. It is not a general schema migration tool. This release adds only new tables. Default database location stays `instance/student_support.db`.

## Use the application

- Student: register, log in, submit any of six support categories, view own cases, log out.
- Staff: an administrator promotes a new fictional account with no existing cases to staff. Staff log in, claim unassigned cases, change status and open confidential notes.
- Administrator: manage roles and active/disabled status, review the latest 100 audit entries, archive eligible closed cases. Administrators do not get confidential case descriptions or notes.
- Disable an account to revoke its current login. Role changes for accounts with owned/assigned cases are refused to preserve existing relationships. Your own administrator account cannot be modified through the dashboard.

## Run repeatable tests

```sh
python -m pytest tests -q
```

Each test creates a database in pytest's temporary directory. Tests use fictional users; they do not read or modify `instance/student_support.db`. Latest recorded run: **46 passed, 0 failed**, 51 WTForms deprecation warnings, 11.70 seconds. This is test-suite elapsed time, not a web response-time benchmark. See `docs/evidence/33_automated_test_results.txt`.

## Submission and limitations

Read `docs/assessment_status.md`, `docs/security_evaluation.md` and `docs/demo_guide.md`. This is an assessed local prototype, not a deployment for real student information. No production HTTPS, database encryption, login rate limiting, email recovery or tamper-proof audit storage is provided. No official module brief was found in the repository: final submission format, word count, marking criteria and declaration requirements must be checked against the lecturer's brief. Deadline supplied by the student: **7 December 2026**. Nothing has been pushed or merged.


## Official brief alignment update

The official brief/scenario have now been reviewed: see docs/assessment_status.md, project_plan.md, architecture.md, test_plan.md and ai_use_statement.md. The student imported the branch, backed up and initialised the database, and saved manual evidence in commit ead529f; earlier import/setup instructions remain as historical handover guidance. Latest tests: docs/evidence/43_note_deletion_regression_tests.txt. Assigned staff may correct their own note entered in error within 15 minutes using an explicit DELETE confirmation; this physically deletes the note and retains an audit event. Closed/archived cases are protected. Do not delete existing evidence notes merely to demonstrate the feature; use a separate fictional note and retain before/after evidence. Restart the development server to load changed Python code.
