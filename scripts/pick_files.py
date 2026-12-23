"""pick_files.py - choose files to index by type, age and folder."""
import pathlib, time

SKIP = {"drafts", "personal", "payroll", "archive"}

def wanted(path, mtime, now, max_age_days=1095):
    parts = {p.lower() for p in pathlib.PurePath(path).parts}
    return (not parts & SKIP and path.lower().endswith((".pdf", ".docx", ".md", ".txt"))
            and now - mtime <= max_age_days * 86400)

if __name__ == "__main__":
    now = time.time()
    print(wanted("handbook/leave.md", now, now), wanted("payroll/june.pdf", now, now))
