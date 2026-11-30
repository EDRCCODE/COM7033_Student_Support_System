
# COM7033 – Database Design

## 1. Purpose

This document explains how the Student Support Case Management System will organise and store information using SQLite and SQLAlchemy.

## 2. Proposed Database Tables

| Table | Purpose |
|---|---|
| users | Store user accounts, email addresses, password hashes and roles. |
| student_profiles | Store student IDs and course information. |
| support_cases | Store support requests, categories, descriptions and case statuses. |
| staff_notes | Store confidential notes written by authorised support staff. |
| audit_logs | Record important system actions and changes. |

## 3. Database Security

- Passwords will be stored as secure hashes.
- Students will only access their own support cases.
- Staff will only access cases they are authorised to manage.
- Confidential staff notes will have restricted access.
- Important changes will be recorded for auditing.
- Database files containing private data will not be uploaded to GitHub.

## 4. Database Table Structure

The proposed database will contain five main tables.

### 4.1 Users Table

The users table will store account information for students, support staff and administrators.

| Field | Data Type | Purpose |
|---|---|---|
| id | Integer | Unique user ID (Primary Key) |
| email | String | Unique login email address |
| password_hash | String | Securely hashed password |
| role | String | Student, Staff or Administrator |
| is_active | Boolean | Whether the account is active |
| created_at | DateTime | Date the account was created |

### 4.2 Student Profiles Table

This table will store information about registered students.

| Field | Data Type | Purpose |
|---|---|---|
| id | Integer | Unique profile ID (Primary Key) |
| user_id | Integer | Linked user ID (Foreign Key, Unique) |
| student_number | String | Unique university student number |
| full_name | String | Student's name |
| course | String | Student's programme |

### 4.3 Support Cases Table

This table will store support requests submitted by students.

| Field | Data Type | Purpose |
|---|---|---|
| id | Integer | Unique case ID (Primary Key) |
| student_id | Integer | User ID of the student who submitted the case |
| assigned_staff_id | Integer | User ID of assigned staff member; may be empty |
| category | String | Type of support requested |
| description | Text | Details of the support request |
| status | String | New, In Progress, Awaiting Student or Closed |
| created_at | DateTime | Date the request was submitted |
| updated_at | DateTime | Date of the latest update |

Support categories will be Academic, Financial, Wellbeing, Disability, Accommodation and Other.

### 4.4 Staff Notes Table

This table will contain confidential notes about support cases.

| Field | Data Type | Purpose |
|---|---|---|
| id | Integer | Unique note ID (Primary Key) |
| case_id | Integer | Related support case ID (Foreign Key) |
| staff_user_id | Integer | Staff member who wrote the note (Foreign Key) |
| note | Text | Confidential note content |
| created_at | DateTime | Date the note was created |

### 4.5 Audit Logs Table

This table will record important system activities.

| Field | Data Type | Purpose |
|---|---|---|
| id | Integer | Unique audit record ID (Primary Key) |
| actor_user_id | Integer | User who performed the action, if known |
| case_id | Integer | Related case ID, if applicable |
| action | String | Type of action performed |
| created_at | DateTime | Date and time of the action |

Audit logs will record necessary action details without unnecessarily copying sensitive case descriptions.

These tables form the initial logical database design. Access controls, data protection and the separation of confidential information will be addressed during implementation.

## 5. Database Relationships and ERD

The database tables will be connected using primary keys and foreign keys.

### 5.1 Table Relationships

- Each student profile belongs to one user account.
- A student can create multiple support cases.
- Each support case belongs to one student.
- A support case may be assigned to one staff member.
- A support case can contain multiple confidential staff notes.
- Each staff note records the staff member who created it.
- Audit logs record important user and case activities.

### 5.2 Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o| STUDENT_PROFILES : has
    USERS ||--o{ SUPPORT_CASES : submits
    USERS o|--o{ SUPPORT_CASES : assigned_to
    SUPPORT_CASES ||--o{ STAFF_NOTES : contains
    USERS ||--o{ STAFF_NOTES : writes
    USERS o|--o{ AUDIT_LOGS : performs
    SUPPORT_CASES o|--o{ AUDIT_LOGS : relates_to

    USERS {
        int id PK
        string email
        string password_hash
        string role
        boolean is_active
        datetime created_at
    }

    STUDENT_PROFILES {
        int id PK
        int user_id FK
        string student_number
        string full_name
        string course
    }

    SUPPORT_CASES {
        int id PK
        int student_id FK
        int assigned_staff_id FK
        string category
        text description
        string status
        datetime created_at
        datetime updated_at
    }

    STAFF_NOTES {
        int id PK
        int case_id FK
        int staff_user_id FK
        text note
        datetime created_at
    }

    AUDIT_LOGS {
        int id PK
        int actor_user_id FK
        int case_id FK
        string action
        datetime created_at
    }
```

### 5.3 Relationship Constraints

- Student profile user IDs must be unique.
- Each support case must belong to an existing student account.
- Assigned staff IDs may be empty until a case is assigned.
- Staff notes must reference valid support cases and staff accounts.
- Audit logs may record actions without a known user or case.
- User permissions must be checked by the Flask application.

### 5.4 Database Design Justification

A relational database is suitable because students, support cases and staff notes are connected.

Separate tables reduce unnecessary duplication and help organise confidential information.

Foreign keys help maintain data integrity. However, foreign keys alone do not protect confidential records. The application must also enforce authentication and access permissions.


## Implementation status — 29 November 2026

The original diagram is the initial design, not a claim all proposed tables exist. Implemented tables are users, support_cases, staff_notes, audit_logs and case_archives. student_profiles remains unimplemented. support_cases also includes title. Staff notes use staff_user_id and note as designed. Audit logs add target_user_id for permission events. case_archives uses case_id as its primary/foreign key, archived_by and archived_at. Existing tables are unchanged; init-db adds the three missing tables. Foreign-key declarations describe relationships; SQLite foreign-key enforcement has not been enabled explicitly, so application checks remain important. The only physical deletion route removes a recent eligible leaf staff-note record and preserves user/case rows and audit history. No account or case deletion route is provided.


## Login-throttle table — 30 November 2026

login_throttles stores bucket (64-character HMAC primary key), failures, window_started (UTC) and nullable locked_until. It has no account foreign key: unknown accounts receive the same generic policy. Two buckets cover an email/source pair and the source alone. The existing users/cases/notes tables are unchanged. Run additive init-db after a private backup to add this table; no table creation occurs automatically on application start.
