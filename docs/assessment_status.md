# Assessment requirements and implementation status — 29 November 2026

## Scope of this review

Sources inspected: requirements.md, complete development_log.md, database_design.md, stride_threat_model.md, models, forms, application routes, all existing templates, stylesheet, run.py, ignore rules and Git history. Starting commit is `9d1c5d9` (student's commit 16). The repository contains a project specification, not the official COM7033 assessment brief. The following are mandatory **within that specification**; this document cannot confirm the full university rubric.

| Requirement | At starting commit | Current result and evidence |
|---|---|---|
| FR01 registration/login | Implemented | Tested hashes, password validation, duplicate rejection, forced student role and valid/invalid login |
| FR02 logout | Implemented | Tested CSRF-protected POST and blocked GET/after logout |
| FR03 role dashboard | Student/staff only | Admin routing added; all three tested |
| FR04 six categories | Other missing | Other added; all six tested |
| FR05 own case tracking | Implemented | Student isolation and archive visibility tested |
| FR06 ID/date/status | Stored; date not displayed | Submission/update dates now displayed; IDs and default status retained |
| FR07 authorised staff viewing | Implemented | Assigned-case filtering retained; cross-role access tested |
| FR08 assignment/status | Implemented | All four statuses, wrong assignee denial, repeated and simultaneous claim tests pass |
| FR09 confidential notes | Missing | Separate note table, author/date, assigned staff only; student, other staff and admin denied; escaping and validation tested |
| FR10 administrator | Missing | Role assignment, disabling and audit view added; live session revocation tested; self-lockout/relationship checks tested |
| FR11 audit | Missing | Case creation, assignment, status, notes, permissions, bootstrap and archive events saved with changes; rollback tested |
| FR12 retention | Missing | Admin archives closed cases unchanged for 365 days; original records retained. No destructive deletion. Policy is a prototype choice requiring institutional review |

## Security traceability

| Requirement | Result |
|---|---|
| SR01 valid login | Valid/invalid/disabled accounts tested |
| SR02 password hashing | Werkzeug hashes retained and tested |
| SR03 student ownership | Query ownership filter and isolation tests |
| SR04 staff authorisation | Assigned staff only for case details, status and notes; queue shows limited metadata |
| SR05 note confidentiality | Students/admin/other staff cannot retrieve notes; no note text copied into audit |
| SR06 validation | Form validation, six allowed categories, role/status allowlists, note limits, 64 KiB request limit tested |
| SR07 parameterised queries | ORM queries used; no raw SQL assembled from input; no full penetration-test claim |
| SR08 session/forms | Global CSRF protection, HTTP-only and SameSite=Lax cookies, disabled user reload checks; HTTPS-only cookie requires deployment configuration |
| SR09 auditing | Atomic application audit writes and administrator review; audit records are not tamper-proof against database operators |
| SR10 storage/transmission | Partial: hashes and Git exclusions implemented; case text is not encrypted at rest and HTTPS is not configured locally |

## Non-functional and data gaps

Student profile fields (student number, full name and course) remain proposed design only; no profile collection UI/table was added because the prioritised functional requirements do not demand it. Usability needs a manual browser walkthrough. No response-time benchmark, load test, accessibility audit or external security scanner run was performed. Backup/restore is tested using fictional SQLite data. Authentication successes/failures and read access are not persisted as audit events. Older actions cannot be retrospectively reconstructed.

## Final submission checklist

- [x] Preserve existing application, records and baseline history; feature branch created in isolated checkout.
- [x] Automated functional/security suite, actual output saved: 46 passed, 0 failed.
- [x] Setup, security evaluation, backup procedure, retention rule and demo guide documented.
- [ ] Import reviewed branch from bundle into original checkout (original Git metadata is write-protected to the agent).
- [ ] Back up original database, then run additive init-db and create a fictional administrator locally.
- [ ] Capture genuine FR09/FR10/archive screenshots in docs/evidence. Capture attempt timed out; no new screenshot is claimed.
- [ ] Confirm official marking rubric, report length, required diagrams, file formats, AI declaration and submission instructions.
- [ ] Review and personalise the final academic report; these technical documents are not a completed rubric-specific report.
- [ ] Review changes and explicitly approve any GitHub push/merge. Neither has been performed.
- [ ] Submit through the university's required system before 7 December 2026.


## Official brief/scenario review — 29 November 2026

The official COM7033 Assessment 1 Brief 2026–27 (5 pages) and Assessment 1 Scenario 2026–27 (3 pages) were supplied and read after the initial implementation. Assessment: Software Artefact, 70%, due 7 December 2026. Required submissions: GitHub URL with application, documentation, meaningful history and AI statement; plus a complete artefact ZIP on Moodle. No separate report word count is specified in these two files.

Merit explicitly calls for secure create/update/delete operations. Archiving alone was not sufficient evidence of deletion. Restricted recent-note deletion has therefore been implemented with confirmation and security tests. Distinction also calls for a customised/polished interface, justified storage/controls, detailed commits, commenting and multiple tests. The new admin/notes pages now reuse the existing stylesheet; no professional design audit is claimed. Most current tests are integration tests, so comprehensive unit and automated browser end-to-end coverage remains a gap against higher bands. Physical database separation/encryption, mentioned in the scenario notes, remain unimplemented; the architecture document makes this explicit.

New supporting documents: project_plan.md, architecture.md, test_plan.md and ai_use_statement.md. The original checklist above is historical: branch import, additive DB setup and browser evidence were subsequently completed by the student (commit ead529f). GitHub push/merge, a dated AI-conversation appendix, final student review and Moodle submission remain outstanding. Assessment bands are not guaranteed by a test count or checklist.
