# Architecture and secure design

The existing Flask application factory is retained. models.py defines persistent records, forms.py validates input, __init__.py retains original authentication/case routes, and management.py holds notes/admin/retention routes. Jinja templates render authorised data. SQLite is appropriate for a small local prototype; write concurrency, high-volume paging and availability require further work before institutional deployment.

```mermaid
flowchart TD
    B["Browser: untrusted input"] --> F["Flask: authentication, CSRF and validation"]
    F --> A["Authorisation: role and case assignment"]
    A --> D["SQLAlchemy and SQLite: records and audit"]
```

## Trust boundaries and decisions

| Boundary | Why checks are necessary | Implemented decision |
|---|---|---|
| Browser to server | Hidden fields/URLs can be forged | CSRF-protected forms, role/status allowlists, length and request-size limits |
| Student to staff/admin routes | Login alone does not authorise privileged work | Server-side role and case ownership/assignment checks |
| Case information to notes | Notes have greater confidentiality needs | Separate notes table; only assigned staff retrieve it; admin role alone is insufficient |
| Application to database | Browser data must not become SQL | ORM expressions and transactions; no SQL assembled from user input |
| Application to Git/submission | Development data is not application source | Exclude .env, database files and private backups |

Separate tables are implemented, not separate physical databases. Physical separation and encryption are mentioned in the scenario's SSDLC implementation notes; these are not implemented here. The prototype uses one SQLite file with application-level access separation. Do not describe table separation as encryption or physical isolation. Password hashing protects passwords but does not encrypt case contents.

The database design document contains the original logical ERD and an implementation-status addendum. Student profile fields remain a design gap. Application transactions couple audit writes with mutations. SQLite foreign-key enforcement is not explicitly enabled; deletion is restricted to leaf staff-note records, leaving case/user references untouched. A real migration, foreign-key enforcement, protected backups and approved retention schedule are deployment improvements.

## Deletion decision

To provide an explicit delete operation without mass deletion of support records, the application allows an assigned staff member to correct their own note entered in error within 15 minutes. Closed/archived cases and other authors' notes are protected. A separate confirmation page requires DELETE and a CSRF token. The note is physically removed and a metadata-only audit event retained atomically. GET merely displays confirmation. This is a prototype correction policy, not an established university records policy. Backups can still contain removed notes; deletion is not proof of erasure from all copies.
