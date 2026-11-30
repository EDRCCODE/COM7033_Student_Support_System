# COM7033 — Software Artefact Development Log

**Project:** Student Support Case Management System
**Module:** COM7033 — Secure Software Development
**Technology:** Python, Flask, SQLite, SQLAlchemy, HTML and CSS

## 1. Project Planning and Design

**14–15 November 2026**

- Defined the purpose of the Student Support Case Management System.
- Documented the functional, security and data requirements.
- Prepared a STRIDE threat model covering potential security threats.
- Designed a relational database structure and entity relationship diagram (ERD).
- Established a GitHub repository for version control.

**Evidence:** `docs/requirements.md`, `docs/stride_threat_model.md`, `docs/database_design.md` and GitHub commit history.

## 2. Website Development

**15 November 2026**

- Created the Flask application structure.
- Developed the homepage using HTML and CSS.
- Configured SQLite and created the Users table.
- Implemented a student registration form with email and password validation.
- Added password hashing and automatic assignment of the student role.
- Added duplicate-email checking and CSRF protection through Flask-WTF.

## 3. Initial Testing

**15 November 2026**

- Confirmed that the Flask registration page displayed successfully.
- Confirmed that a fictional student account could be created.
- Verified that the account existed in SQLite.
- Confirmed that the account role was `student`.
- Confirmed that a password-hash value was present.
- Tested duplicate registration and confirmed that the application rejected the repeated email address.
- Ran a Python syntax check without reported errors.

**Limitation:** These were initial manual and syntax checks. Further automated functionality and security testing is required.

## 4. Version Control

**16 November 2026**

- Committed and pushed the student registration implementation to GitHub.
- Confirmed successful upload to the `main` branch.

**Commit:** `d6038fb` — `feat: implement secure student registration`

## 5. Remaining Development Work

- Implement secure login and logout.
- Develop student, staff and administrator functionality.
- Implement support-case management and access controls.
- Complete automated tests and security testing.
- Evaluate residual risks and design limitations.
- Prepare user documentation, deployment guidance and the AI-use declaration.

## 6. Development Reflection

The initial development established a functioning registration workflow and database connection. Further implementation and testing are necessary before the system can be considered complete or adequately secured for the assessment scenario.

## Authentication and Logout Testing — 22 November 2026

- Implemented student login using Flask-Login.
- Verified that an incorrect password is rejected.
- Added a protected student dashboard.
- Implemented logout using a POST form with CSRF validation.
- Confirmed successful logout redirects to the login page.
- Confirmed the dashboard is inaccessible after logout.

### Evidence
- 05_login_success.png
- 06_invalid_password.png
- 07_unauthorised_access.png
- 08_logout_success.png
- 09_dashboard_blocked_after_logout.png

### Remaining Work
- Enforce student-only role permissions.
- Implement automated authentication and security tests.
- Develop student support-case management functionality.


## Support Case Development and Testing — 28 November 2026

### Development Completed
- Created the SupportCase database model using Flask-SQLAlchemy.
- Created the support_cases table in SQLite.
- Developed the SupportCaseForm with input validation.
- Created the New Support Request webpage.
- Implemented student-only access checks for case submission.
- Added CSRF protection to the submission form.
- Added the Submit a Support Request link to the dashboard.
- Implemented confirmation messages after successful submission.

### Testing Completed
- Verified that the support_cases table exists.
- Successfully submitted fictional support requests.
- Confirmed four support cases were saved in SQLite.
- Verified that the records belong to test student ID 1.
- Confirmed that saved cases have the status "open".
- Confirmed that the success message appears on the dashboard.

### Assessment Evidence
- 10_support_cases_database_verification.png
- 11_support_case_submission_success.png

## Student Case Viewing and Access Control — 28 November 2026

### Development Completed
- Implemented the protected /cases route.
- Created the My Support Requests webpage.
- Added a dashboard link to view submitted cases.
- Filtered database records using the logged-in student's ID.
- Added a student-role access check.

### Manual Testing
- Confirmed Student 1 could view four saved support cases.
- Registered and logged in using a second fictional student account.
- Confirmed Student 2 could not see Student 1's cases.

### Assessment Evidence

- docs/evidence/12a_my_support_requests_top.png
- docs/evidence/12b_my_support_requests_bottom.png
- docs/evidence/13_student_case_isolation.png

### Remaining Work
- Develop automated tests for student-specific case access and isolation.
- Test student-only role restrictions using non-student accounts.
- Implement authorised staff and administrator functions.
- Implement secure case updates and management.
- Develop automated functional and security tests.
- Complete the README, security evaluation and final documentation.

## Staff Authentication and Access Control — 28 November 2026

### Development Completed
- Created a protected Staff Dashboard.
- Extended login authentication to support student and staff roles.
- Preserved password hashing and password verification.
- Created a test staff account directly in the local database.
- Kept public registration restricted to student accounts.
- Added a POST-based logout form with CSRF protection to the Staff Dashboard.

### Manual Testing
- Confirmed successful staff login and dashboard access.
- Verified students receive 403 Forbidden when accessing the Staff Dashboard.
- Verified staff receive 403 Forbidden when accessing the Student Dashboard.
- Tested staff logout.
- Confirmed the Staff Dashboard requires login again after logout.

### Assessment Evidence
- docs/evidence/14_student_blocked_from_staff_dashboard.png
- docs/evidence/15_staff_login_success.png
- docs/evidence/16_staff_blocked_from_student_dashboard.png
- docs/evidence/17_staff_dashboard_blocked_after_logout.png

### Remaining Work
- Implement staff support-case viewing and management.
- Implement authorised case status updates.
- Develop automated functional and security tests.
- Complete security evaluation and final documentation.

## Staff Assigned Case Viewing — 28 November 2026

### Development Completed
- Assigned test support Case 1 to Staff User 3 in the local database.
- Updated the protected Staff Dashboard to retrieve cases assigned to the logged-in staff member.
- Displayed assigned case ID, subject, category, description and status.
- Preserved the staff logout function.

### Manual Testing
- Logged in using the authorised test staff account.
- Confirmed Case 1 appeared on the Staff Dashboard.
- Confirmed unassigned Cases 2, 3 and 4 were not displayed.

### Assessment Evidence
- docs/evidence/18_staff_assigned_case_view.png

### Remaining Work
- Implement an authorised case-assignment process.
- Implement secure staff case status updates.
- Add automated access-control and functional tests.
- Complete final documentation and security evaluation.
## Staff Case Status Updates and Security Testing — 28 November 2026

### Development Completed
- Added CaseStatusForm with Open, In Progress and Resolved options.
- Implemented a protected POST route for case status updates.
- Restricted updates to staff assigned to the relevant case.
- Added status-update controls to the Staff Dashboard.

### Manual and Security Testing
- Successfully updated Case 1 from open to in_progress.
- Verified that the updated status was saved in SQLite.
- Confirmed unauthenticated requests redirect to login (302).
- Confirmed student status-update attempts are denied (403).
- Confirmed staff cannot update an unassigned case (404).
- Confirmed unauthorised attempts did not change case statuses.
- Confirmed requests without a CSRF token are rejected (400).

### Assessment Evidence
- docs/evidence/19_staff_case_status_update_success.png
- docs/evidence/20_case_status_database_verification.png
- docs/evidence/21_student_status_update_denied.png
- docs/evidence/22_staff_unassigned_case_update_denied.png
- docs/evidence/23_csrf_missing_token_rejected.png

### Remaining Work
- Implement an authorised case-assignment process.
- Develop repeatable automated functional and security tests.
- Complete security evaluation, README and final documentation.

## Case Status Alignment with FR08 — 29 November 2026

### Development Completed
- Updated the default support case status from "open" to "new".
- Updated the status form to include New, In Progress, Awaiting Student and Closed.
- Created a SQLite database backup before changing existing records.
- Migrated existing "open" statuses to "new".
- Preserved Case 1 with its existing "in_progress" status.
- Updated the Staff Dashboard dropdown to display each case's current status.

### Verification
- Confirmed all four existing support cases were preserved.
- Confirmed the updated status form imports successfully.
- Confirmed Case 1 displays "in_progress" on the Staff Dashboard.
- Confirmed the dropdown automatically selects "In Progress".

### Assessment Evidence
- docs/evidence/24_case_status_migration_success.png
- docs/evidence/25_staff_status_dropdown_verified.png

### Remaining Work
- Implement authorised staff case assignment under FR08.
- Implement confidential internal staff notes under FR09.
- Develop automated tests and complete final security documentation.

## Staff Case Assignment — 29 November 2026

### Development Completed
- Added CaseAssignmentForm with CSRF protection.
- Created a protected POST route for staff case assignment.
- Added an Unassigned Support Requests section to the Staff Dashboard.
- Added Assign to Me buttons for unassigned cases.
- Used a conditional database update to prevent claiming an already-assigned case.

### Functional Testing
- Successfully assigned Case 2 to Staff User 3.
- Verified the assignment in the SQLite database.
- Confirmed Cases 3 and 4 remained unassigned.

### Security Testing
- Unauthenticated assignment request redirected to login (302).
- Student assignment attempt rejected (403).
- Missing CSRF token rejected (400).
- Attempt to claim an already-assigned case rejected (404).
- Confirmed rejected attempts did not change the tested assignments.

### Assessment Evidence
- docs/evidence/26_unassigned_support_requests.png
- docs/evidence/27_staff_case_assignment_success.png
- docs/evidence/28_staff_case_assignment_database_verification.png
- docs/evidence/29_unauthenticated_case_assignment_denied.png
- docs/evidence/30_student_case_assignment_denied.png
- docs/evidence/31_case_assignment_csrf_protection.png
- docs/evidence/32_already_assigned_case_rejected.png

### Remaining Work
- Add automated functional and security tests.
- Test concurrent assignment attempts.
- Implement confidential internal staff notes under FR09.
- Implement administrator functions under FR10.
- Complete security evaluation and final documentation.


## Completion branch — 29 November 2026

Baseline: 9d1c5d9 (commit 16). Inspected all existing source/templates and project specification. Existing checkout was clean. Original Git metadata is read-only in this environment, so an isolated local clone at /tmp/com7033-completion uses branch assessment/completion. Original code/database left untouched; no live migration performed.

### Batch 1: functionality and security

- Added confidential notes restricted to assigned staff, with author/time and validation.
- Added administrator role routing, account permissions/disable controls and latest-100 audit view.
- Added audit events atomically alongside case/permission changes; generic database error rollback.
- Added global CSRF, security headers and request limit. Disabled users lose existing access on next request.
- Added Other category, case date display and working home navigation.
- Added non-destructive administrator archive for closed cases unchanged for 365 days, using a new marker table.
- Added explicit additive init-db and hidden-password create-admin commands. Neither was run on the original database.

### Batch 2: repeatable tests

Initial test command imported original checkout and failed collection (no tests run). Corrected working directory. First executed run: 27 passed, 1 failed (missing-CSRF notes request returned a validation page instead of HTTP 400). Added global CSRF protection; next run 33 passed. Expanded final run: **46 passed, 0 failed, 51 WTForms deprecation warnings, 11.70 seconds**. Includes two concurrent assignment requests, rollback on simulated database failure and fictional SQLite backup/restore integrity checks. Real output saved as docs/evidence/33_automated_test_results.txt.

### Batch 3: documentation and evidence

Added README, pinned direct dependencies, requirement traceability, security evaluation, backup/retention procedure, demo instructions and an AI-use draft requiring personal review. Updated database/threat-model status to distinguish original design from current code. Browser screenshot attempt timed out; listening-socket restriction prevented a local server smoke test. New screenshot evidence is still outstanding; existing screenshots are inherited. No invented evidence.

### Checkpoint status

Tested: 46 passing automated tests on temporary databases. Saved: code, tests, real output and technical documentation. Commit/bundle status is recorded in docs/handover.md after repository checks. No push or merge authorised or performed. Remaining: original-database setup after backup, manual demonstration/screenshots, official rubric check and student-authored final submission review. Full production security is not claimed.

## Local setup and manual verification — 29 November 2026

- Imported and switched to assessment/completion.
- Ran automated tests locally: 46 passed, 0 failed,
  51 WTForms deprecation warnings in 11.33 seconds.
- Created a database backup; integrity check returned OK.
- Ran init-db and created a fictional administrator account.
- Verified administrator login and dashboard display.
- Saved a confidential note for Case 2 as assigned Staff User 3.
- Confirmed the note was absent from the student's case page.
- Confirmed direct student access to the notes page was forbidden.
- Verified the note_added audit entry without confidential note text.
- Disabled fictional User 2 and observed login rejection.
- Reactivated User 2 and successfully logged in again.
- Saved screenshots 34–42 in docs/evidence.

These checks do not constitute a complete security assessment.
No push or merge was performed during these steps.


## Official-brief alignment batch — 29 November 2026

Read the supplied official brief/scenario. Identified explicit merit CRUD deletion requirement, remaining interface inconsistency and SSDLC documentation gaps. Added a confirmation-based physical delete operation limited to an assigned staff member's own note within 15 minutes; closed/archived cases protected. No live record was deleted during implementation. No schema migration was required. Added negative/rollback tests against temporary fictional databases. Reused existing CSS on admin/notes/confirmation pages and relabelled the shared login page as Account Login. Added planning, architecture, test-plan and truthful AI-disclosure documents. Latest executed results are saved in evidence/43_note_deletion_regression_tests.txt. No GitHub push or merge performed. Manual verification of this new deletion page/styling and dated AI-conversation evidence remain pending.

## Deletion workflow manual verification — 29 November 2026

- Verified the styled administrator dashboard.
- Observed a Conflict response during an initial deletion attempt;
  the precise cause was not independently confirmed.
- Created a new disposable fictional note on Case 2.
- Opened the deletion confirmation page and confirmed with DELETE.
- Verified the disposable note disappeared and the earlier note remained.
- Verified the audit entry note_deleted:2, Actor 3, Case 2.
- Saved screenshots 44–47 in docs/evidence.
- Automated regression output is saved in evidence file 43:
  55 passed, 0 failed, 58 deprecation warnings in 13.44 seconds.
- No GitHub push or merge performed.


## AI evidence review — 30 November 2026

Inspected the two saved conversation screenshots. Renamed the implementation summary from 48 to 49 and the testing summary from 49 to 50 to match their actual contents. Updated the AI statement to reference those two existing excerpts only; no original-request screenshot is claimed. Screenshot filenames identify the 29 November conversation; capture dates may differ. Images were not edited. No push or merge performed.


## Final documentation review — 30 November 2026

Reviewed README, handover, assessment checklist, security evaluation, demo guide, database design, backup/retention notes and test plan. Removed obsolete temporary-bundle setup from current setup guidance, distinguished historical 46-test output from the expanded 55-test run, replaced draft/planned evidence references with actual files 34–47 and 49–50, and corrected claims that no deletion route existed. Recorded the student's ZIP integrity check and extracted-source run (55 passed, 58 warnings, 13.51 seconds) observed in the supplied screenshot. No new tests were run for these documentation-only corrections. The existing virtual environment was reused for the extracted-source test; a fresh dependency installation is not claimed. Source/application/database unchanged by this review. These edits require a new commit and rebuilt ZIP. No push or merge performed.


## Repeated-login protection — 30 November 2026

At the student's request, extended login with persisted source/email-pair failure counting and a shared source budget. Five pair failures or thirty source failures within 15 minutes trigger a 15-minute restriction, HTTP 429, generic warning and Retry-After. SQLite UPSERT protects increments; HMAC bucket IDs avoid storing raw email/IP in the counter table. Added metadata-only restriction audit entries and equal-cost dummy password verification for unknown/disabled users. Blocked requests do not prolong the restriction and correct credentials do not bypass it. No global victim-account lock is imposed; shared-source and distributed-attack limitations are documented. Added automated integration tests using disposable SQLite and a controlled clock. New full-suite output is saved unchanged in evidence/51_login_throttling_tests.txt. Updated security, database, test and AI-use documentation. No live database initialisation/record change, manual browser claim, commit, push or merge is made at this implementation checkpoint. Additive init-db is required before restarting the working application; a rebuilt final ZIP is required after commit.

Executed final suite: **67 passed, 0 failed, 58 WTForms deprecation warnings in 21.65 seconds**. Persistent-block and parallel-counter checks passed. Exact output: docs/evidence/51_login_throttling_tests.txt. Documentation whitespace check passed. This checkpoint is saved but not committed.


## Login-throttling manual verification — 30 November 2026

The student created a fresh private backup before enabling the feature; its integrity check returned OK. Following table-setup/restart instructions, the student exercised the login page with fictional student003@example.com and supplied the generic temporary-block warning screenshot. The student then reported that the correct password was also rejected during the active restriction. Evidence saved as docs/evidence/48_login_attempts_temporarily_blocked.png, using the previously unused number 48. File 51 contains the actual 67-pass automated output; files 49–50 remain the AI conversation evidence. Manual recovery after expiry has not yet been observed and is not claimed; controlled-clock automated expiry tests passed. No passwords are recorded in this log. No push or merge performed.
