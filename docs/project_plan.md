# Project plan and risk assessment

## Business objective and scope

Replace inconsistent email/spreadsheet support tracking with authenticated student requests, staff assignment/status management, confidential notes and administrator oversight. The client is a university support service. This is a local assessment prototype using fictional data, not a production service.

## Milestones and actual evidence

| Stage | Work and evidence | Status |
|---|---|---|
| Requirements | docs/requirements.md; role and data sensitivity analysis | Completed; official brief reviewed 29 November |
| Planning/design | STRIDE, trust boundaries, database design; this retrospective milestone summary | Documented; not presented as a pre-existing dated plan |
| Initial implementation | Registration, authentication, cases, assignment, status; commits through 9d1c5d9 | Implemented |
| Completion | Notes/admin/audit/archive and automated tests; 43401e8, 3f6ac8d | Implemented |
| Local verification | Student ran 46 passing tests, backed up/setup DB, browser checks; screenshots 34–42, commit ead529f | Verified with supplied screenshots |
| Brief alignment | Restricted note deletion and consistent page styling; repeatable tests | See latest test output and development log |
| Packaging/submission | Check README, disclosure, evidence and source ZIP; approve GitHub publication | Pending student review/publication/submission |

Resources: existing Mac, Python virtual environment, Flask, Flask-Login, Flask-WTF, SQLAlchemy, SQLite, pytest, VS Code and GitHub. Deadline: 7 December 2026; student has limited remaining availability. Prioritise working controls and truthful evidence over additional features. No invented hours or task-completion dates are assigned.

## Preliminary and remaining risks

| Risk | Consequence | Response |
|---|---|---|
| Database changes during rushed work | Loss of existing cases | Backup before additive table creation; tests use temporary databases; no bulk data replacement |
| Scope expansion | Submission incomplete | Prioritise explicit rubric gaps, then package and review |
| Sensitive data disclosure | Confidentiality loss | Fictional data only, access checks, Git exclusions, no notes in audit text |
| AI assistance exceeds understanding | Student cannot explain work | Transparent disclosure, preserve chat evidence, use demo guide and review code |
| Local-only commits | Assessor cannot access work | Review feature branch and request explicit approval before pushing |
| Misleading evidence | Assessment integrity risk | Actual test output, genuine screenshots, identify pending checks |
