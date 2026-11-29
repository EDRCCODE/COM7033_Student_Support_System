# Demonstration and explanation

Use fictional accounts only. Start with the setup steps in README. These are instructions for a manual demonstration, not a claim it has already been performed.

1. Register two students. Explain: public registration always creates students, so a visitor cannot choose administrator privileges.
2. Log in as Student A, create a request, show its ID/date/status. Log in separately as Student B and show that A's request is absent.
3. Use the administrator created with the local CLI to promote a new fictional account (without cases) to staff. Explain: role assignment is restricted to administrators.
4. Log in as staff, claim a request, change it to In Progress, then Awaiting Student or Closed. Explain: the database only assigns a still-unassigned case, preventing two staff claiming it.
5. Open Confidential staff notes, add a fictional note, refresh to show the author/time. Log in as the student separately: their case page has no staff note. A second staff account cannot open the note URL unless assigned to that case.
6. Open administrator audit view. Explain: it records who changed what without duplicating the confidential note. Disable a fictional account and demonstrate its existing session being refused on its next request.
7. Run `python -m pytest tests -q`. Explain: each test creates its own temporary database. Existing student records are not used. Show real saved output and describe the unimplemented security controls honestly.
8. Explain archive: Closed cases unchanged for 365 days are eligible; the administrator can remove them from the staff queue while preserving historical records. Do not change real timestamps to manufacture an eligible case for evidence.

## Genuine screenshots still to capture

Save screenshots under `docs/evidence`: `34_confidential_staff_note.png`, `35_student_notes_hidden.png`, `36_admin_accounts.png`, `37_admin_audit_log.png`, `38_disabled_account_denied.png`. Include only fictional data. Do not create images styled as screenshots from prose or report test results as screenshots. These filenames are planned, not existing evidence.

## AI-use statement draft — adapt truthfully

I used ChatGPT/Codex to inspect my existing Flask project and assist with implementing confidential staff notes, administrator functions, audit logging, archiving, automated tests and technical documentation. The assistance extended commit 9d1c5d9. I reviewed [describe what you actually reviewed], ran/demonstrated [describe what you actually ran], and can explain [describe your understanding]. I have disclosed remaining limitations and followed my module's AI-use requirements.

Do not retain bracketed claims without completing them. Do not invent an AI percentage or promise AI-detector outcomes. Retain the conversation and Git changes as genuine evidence of assistance.
