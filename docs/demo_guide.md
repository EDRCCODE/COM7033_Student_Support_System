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

## Restricted deletion demonstration

On an open assigned case create a new disposable fictional note, open its correction link, inspect the warning, type DELETE and submit within 15 minutes. Show that the earlier notes/case remain and the administrator audit contains note_deleted:<id>. Do not use an existing evidence note. Closed/archived cases, old notes, other authors and unassigned staff are denied; negative paths are covered by automated tests. The 15-minute policy is a prototype decision.

## Actual evidence and declaration

Screenshots 34–42 document original local tests/browser checks. Screenshots 44–47 document styling, deletion confirmation/result and audit. File 43 is actual expanded pytest output. Conversation images 49–50 document AI assistance; the numbering gap is intentional after renaming files to match their content. See ai_use_statement.md for the final disclosure, rather than copying a draft statement from this guide. Do not reconstruct images or claim tests not run.
