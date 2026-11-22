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