# COM7033 – STRIDE Threat Model

## 1. Purpose

This document identifies possible security threats to the Student Support Case Management System and explains how the proposed application will reduce these risks.

## 2. STRIDE Analysis


The following analysis identifies six possible security threats to the proposed Student Support Case Management System.

| ID | STRIDE Threat | Example in Our Website | Planned Security Control |
|---|---|---|---|
| T01 | Spoofing | Someone attempts to log in using another user's account. | Secure authentication, password hashing and login rate limiting. |
| T02 | Tampering | A student attempts to change a support case status without permission. | Server-side access control, input validation and CSRF protection. |
| T03 | Repudiation | A staff member denies changing or closing a support case. | Audit logs recording important actions, user IDs and timestamps. |
| T04 | Information Disclosure | A student attempts to view another student's confidential support request. | Ownership checks, role-based access control and restricted staff notes. |
| T05 | Denial of Service | Repeated requests attempt to make the website unavailable. | Rate limiting, request-size limits and appropriate error handling. |
| T06 | Elevation of Privilege | A student attempts to gain administrator permissions. | Secure role assignment and server-side permission checks. |


## 3. Security Risk Assessment

The identified threats have been assessed based on their likelihood and possible impact on the Student Support Case Management System.

| Threat ID | Likelihood | Impact | Risk Level |
|---|---|---|---|
| T01 - Spoofing | Medium | High | High |
| T02 - Tampering | Medium | High | High |
| T03 - Repudiation | Medium | Medium | Medium |
| T04 - Information Disclosure | Medium | High | High |
| T05 - Denial of Service | Medium | Medium | Medium |
| T06 - Elevation of Privilege | Medium | High | High |

### 3.1 High-Priority Risks

**T01 - Spoofing:** An attacker could access a student or staff account and view confidential information.

**T02 - Tampering:** Unauthorised changes to support cases could affect the accuracy of case records.

**T04 - Information Disclosure:** Exposure of personal or sensitive student information could cause serious privacy harm.

**T06 - Elevation of Privilege:** A student gaining staff or administrator permissions could access restricted system functions.

### 3.2 Risk Assessment Limitations

These are initial risk ratings based on the proposed system design. They will be reviewed during implementation and security testing.



## 4. Threat Mitigation and Security Testing

This section explains how the identified security threats will be reduced and how the planned security controls will be tested.

### 4.1 Threat Mitigation Plan

| Threat ID | Security Requirement | Planned Mitigation | Planned Security Test |
|---|---|---|---|
| T01 - Spoofing | SR01, SR02 | Use secure login, password hashing and login rate limiting. | Check that incorrect passwords are rejected and passwords are stored as hashes. |
| T02 - Tampering | SR04, SR06, SR08 | Check user permissions on the server, validate inputs and protect forms against CSRF. | Check that students cannot change case statuses or submit unauthorised updates. |
| T03 - Repudiation | SR09 | Record important actions with user IDs, timestamps and action details. | Check that staff case updates create accurate audit records. |
| T04 - Information Disclosure | SR03, SR04, SR05 | Check case ownership and restrict confidential information to authorised staff. | Check that one student cannot view another student's case or internal staff notes. |
| T05 - Denial of Service | SR06, SR08 | Apply request-size limits, login rate limiting and appropriate error handling. | Check that oversized requests are rejected and configured rate limits work. |
| T06 - Elevation of Privilege | SR03, SR04 | Assign roles through an authorised process and check permissions on every protected route. | Check that students cannot access staff or administrator functions. |

### 4.2 Security Testing Approach

The application will be tested using Python and pytest.

The planned tests will check:

- Whether login rejects incorrect credentials.
- Whether passwords are securely hashed.
- Whether students can access only their own cases.
- Whether unauthorised users are prevented from changing case statuses.
- Whether confidential staff notes remain restricted.
- Whether important case changes create audit records.
- Whether invalid inputs and oversized requests are rejected.
- Whether students are prevented from gaining administrator permissions.

### 4.3 Expected Security Outcomes

The expected outcome is a system that protects sensitive student information and prevents common forms of unauthorised access.

Security controls will be tested during development. Any weaknesses identified will be documented and corrected where possible.

### 4.4 Remaining Risks

Security controls can reduce risks but cannot guarantee complete protection.

Possible remaining risks include stolen user credentials, misuse by authorised staff and temporary system unavailability.

These risks will be considered during the final security evaluation.

## 5. System Components and Trust Boundaries

This section identifies the main components of the proposed Student Support Case Management System and explains where security checks are needed.

### 5.1 Main System Components

| Component | Purpose |
|---|---|
| User Browser | Allows students, staff and administrators to access the website. |
| Flask Application | Processes requests, applies security rules and manages website functions. |
| Authentication System | Verifies users and manages secure sessions. |
| Access Control | Checks which cases and functions each user can access. |
| SQLite Database | Stores users, support cases and other necessary records. |
| Audit Logging | Records important system actions and changes. |

### 5.2 Trust Boundaries

**TB01 - Browser to Flask Application**

Information submitted through the browser cannot be automatically trusted.

The application must check authentication, permissions and input validity before processing requests.

**TB02 - Flask Application to Database**

The database must not be directly accessible to website users.

The Flask application will use controlled database operations to store and retrieve authorised information.

**TB03 - Student to Staff Functions**

Students must not access staff-only pages or change case statuses.

The application must check user roles and case permissions on the server.

**TB04 - General Case Information to Confidential Staff Notes**

Staff notes must be protected from students and unauthorised staff.

Only permitted users should be able to view or change confidential notes.

### 5.3 Planned Data Flow

1. A user opens the website and logs in.
2. Flask verifies the user's credentials.
3. The system checks the user's role and permissions.
4. The user submits or requests information.
5. Flask validates the request and checks access rights.
6. The application reads or updates authorised database records.
7. Important actions are recorded in the audit log.
8. The website displays only information the user is allowed to see.

### 5.4 Security Design Principle

The system will not trust information simply because it comes from a logged-in user's browser.

Authentication, authorisation and input validation will be applied on the server to protect student information.


## Implemented-control review — 29 November 2026

The earlier tables describe planned controls. See security_evaluation.md for tested implementation and remaining risks. Persisted login throttling was subsequently implemented on 30 November (see evidence/51_login_throttling_tests.txt and security_evaluation.md). Production HTTPS, general endpoint rate limits and at-rest encryption remain unimplemented. See assessment_status.md for requirement traceability and evidence/43_note_deletion_regression_tests.txt for the expanded actual test output (file 33 retains earlier results).
