
# COM7033 – Student Support Case Management System

## 1. Business Problem

The university currently manages student support requests using emails and spreadsheets. This makes it difficult to manage cases consistently, protect sensitive student information and keep reliable records of case updates.

A secure web application is needed to help students submit support requests and allow authorised university staff to manage and track cases more effectively.

## 2. Project Aim

The aim of this project is to design and develop a secure Student Support Case Management System using Python, Flask and a database.

The system will allow students to submit support requests and check their progress. Authorised support staff will manage cases, while administrators will oversee user accounts and access permissions.

## 3. Stakeholders and User Roles

The main stakeholders are students, university support staff and system administrators.

### 3.1 Students

Students will use the system to:
- Register and log in securely.
- Submit requests for academic, financial, wellbeing, disability or accommodation support.
- View and track their own support requests.
- Check the current status of their cases.

Students must not be able to access other students' cases or confidential staff notes.

### 3.2 Support Staff

Authorised support staff will use the system to:
- Log in securely.
- View cases they are authorised to manage.
- Review and update support requests.
- Change case statuses.
- Add confidential internal staff notes.
- Close cases when they are resolved.

### 3.3 Administrators

Administrators will use the system to:
- Manage user accounts.
- Assign staff and administrator permissions.
- Monitor system activities.
- Review audit records.
- Oversee system security and access control.

## 4. Functional Requirements

The Student Support Case Management System will provide the following functions.

| ID | Functional Requirement |
|---|---|
| FR01 | Students can register an account and log in securely. |
| FR02 | Registered users can log out of the system. |
| FR03 | The system automatically displays the correct dashboard based on the user's assigned role. |
| FR04 | Students can submit support requests under Academic, Financial, Wellbeing, Disability, Accommodation or Other. |
| FR05 | Students can view their own support requests and track their progress. |
| FR06 | Each support request has a unique ID, submission date and status. |
| FR07 | Authorised support staff can view and manage relevant support requests. |
| FR08 | Authorised staff can assign cases and change their status to New, In Progress, Awaiting Student or Closed. |
| FR09 | Authorised staff can add internal notes that are hidden from students. |
| FR10 | Administrators can manage user accounts and assign staff permissions. |
| FR11 | The system records important activities, including case updates and changes to user permissions. |
| FR12 | Authorised users can archive or delete appropriate records according to defined data-retention rules. |

### 4.1 Role-Based Access

- Students can access only their own support requests.
- Support staff can access only cases they are authorised to manage.
- Administrators can manage user accounts and permissions.
- Students cannot assign themselves staff or administrator roles.

### 4.2 Case Status Workflow

A new support request starts with the status "New".

Authorised staff can change the status to "In Progress" or "Awaiting Student" as appropriate.

When the case is resolved, authorised staff can mark it as "Closed".

The system will record relevant changes for accountability.

## 5. Security Requirements

The Student Support Case Management System must protect student information and prevent unauthorised access.

### 5.1 Security Requirements

| ID | Security Requirement | Purpose |
|---|---|---|
| SR01 | Users must log in with valid credentials. | Prevent unauthorised access. |
| SR02 | Passwords must be securely hashed before storage. | Protect user passwords. |
| SR03 | Students must only access their own support requests. | Protect student privacy. |
| SR04 | Support staff must only access authorised cases. | Prevent unauthorised staff access. |
| SR05 | Internal staff notes must be hidden from students. | Protect confidential information. |
| SR06 | The system must validate user input. | Prevent invalid or harmful data. |
| SR07 | Database operations must use safe, parameterised queries. | Reduce SQL injection risks. |
| SR08 | User sessions and forms must be protected against unauthorised actions. | Reduce session and CSRF risks. |
| SR09 | Important system activities must be recorded in audit logs. | Support accountability. |
| SR10 | Sensitive data must be protected during storage and transmission. | Maintain confidentiality. |

### 5.2 Data Sensitivity

The system will manage different types of information.

- Student names, IDs and course details: Personal information.
- Support request descriptions: Potentially sensitive information.
- Disability and wellbeing requests: May contain special category personal data requiring additional protection.
- Internal staff notes: Confidential information accessible only to authorised staff.
- Passwords: Security-sensitive information that must never be stored in plain text.

### 5.3 Security Objectives

The system will follow three main security principles:

**Confidentiality:** Only authorised users can access information.

**Integrity:** Information must be accurate and protected against unauthorised changes.

**Availability:** The system should remain accessible to authorised users when needed.

### 5.4 Planned Security Controls

The proposed system will use:

- Password hashing for account security.
- Role-based access control for user permissions.
- Input validation and CSRF protection.
- Secure session management.
- Safe database queries and protected data storage.
- Audit logging for important actions.
- Appropriate encryption and backup measures for sensitive data.

## 6. Data Requirements and Classification

The Student Support Case Management System will store information needed to manage student support requests. The data must be protected according to its sensitivity.

### 6.1 Data Requirements

| Data Field | Purpose | Sensitivity |
|---|---|---|
| Student ID | Identify each student | Personal |
| Student Name | Identify the student | Personal |
| Course | Record the student's programme | Personal |
| Email Address | Support account login | Personal |
| Password Hash | Securely verify user login | Highly sensitive |
| Support Request ID | Identify each support case | Internal |
| Support Category | Identify the type of support needed | Potentially sensitive |
| Request Description | Explain the student's problem | Highly sensitive |
| Submission Date | Record when a case was created | Internal |
| Case Status | Track progress of the request | Internal |
| Assigned Support Staff | Identify the responsible staff member | Internal |
| Internal Staff Notes | Record confidential case information | Highly sensitive |
| Last Updated Date | Track case changes | Internal |
| Audit Logs | Record important system activities | Confidential |

### 6.2 Data Access Rules

- Students can view their own personal information and support requests.
- Support staff can view and update cases they are authorised to manage.
- Internal staff notes must not be visible to students.
- Administrators can manage accounts and permissions without automatically receiving access to every confidential case detail.
- Passwords must never be stored as plain text.

### 6.3 Data Protection Measures

The system will:

- Collect only information needed to provide student support.
- Use secure authentication and role-based access.
- Protect sensitive data using appropriate storage and encryption controls.
- Record important changes in audit logs.
- Keep confidential information separate where appropriate.
- Use secure backup and data-retention procedures.
- Use fictional student records during development and testing.

## 7. Non-Functional Requirements

Non-functional requirements explain how well the Student Support Case Management System should work.

### 7.1 Usability
- The website should be easy for students and staff to use.
- Forms and dashboards should have clear instructions.
- The system should display helpful success and error messages.

### 7.2 Reliability
- Support requests must be saved correctly.
- The system should handle errors without losing information.
- Important case updates must be recorded accurately.

### 7.3 Performance
- The website should respond promptly during normal use.
- Response times will be measured during testing.

### 7.4 Maintainability
- Python code should be organised into separate modules.
- The project should include clear documentation.
- The application should be easy to test and update.

### 7.5 Security
- The system must protect confidential student information.
- Users must only access information they are authorised to see.
- Sensitive technical details must not appear in error messages.

### 7.6 Backup and Recovery
- The system should support secure database backups.
- A backup and recovery procedure will be documented and tested.
