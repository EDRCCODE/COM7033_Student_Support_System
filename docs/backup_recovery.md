# Backup, recovery and retention

## Private backup before additive setup

Stop the app. Keep backups outside the repository with restricted access and encrypted storage. From the project root, use Python's SQLite backup API (replace the destination with your private backup location):

```python
import sqlite3
from pathlib import Path
source_path = Path('instance/student_support.db')
assert source_path.exists(), 'Stop: database file not found'
source = sqlite3.connect(source_path.resolve().as_uri() + '?mode=ro', uri=True)
backup = sqlite3.connect('/PRIVATE/PATH/student_support_before_completion.db')
source.backup(backup)
assert backup.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
backup.close()
source.close()
```

This code is a procedure, not a claim that a live backup has been taken. Automated implementation tests used temporary databases. Before local setup, the student separately created a private backup in the ignored instance directory with an OK integrity check; see development_log.md. The automated backup/recovery test created a fictional database, copied it using SQLite backup, restored to a third file and verified user/case counts plus integrity_check.

## Restore

Stop the app. Preserve the current database as a separate private backup first. Restore the selected backup to a **new path**, run integrity_check, compare expected row counts, then point an isolated application configuration at it and manually verify fictional records. Replace the working database only after checking the restored copy. Never overwrite the only copy. Never upload database files or backups to GitHub.

## Prototype retention rule (FR12)

An administrator may archive a case only when it is Closed and its updated_at timestamp is at least 365 days old. Archive markers live in a new table, preserving all original case rows, notes and references. Archived cases disappear from the staff work queue and cannot receive new staff notes/status updates. Students continue to see their own historical cases. Audit logs record who archived the case and when. No case deletion, automated purge or unarchive interface is implemented. A separate 15-minute recent-note correction/deletion workflow exists; it does not purge archived cases or erase backup copies. Administrator archive controls reveal case ID only.

365 days is a conservative prototype workflow choice, not an assertion about university policy or a legal retention period. Obtain the university's retention schedule before real deployment. SQLite files and backups remain sensitive even after archiving.
