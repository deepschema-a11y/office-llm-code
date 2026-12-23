"""purge.py - which dated log files are past their retention period."""
import datetime, re

def expired(names, today, keep_days=90):
    out = []
    for name in names:
        m = re.search(r"(\d{4})-(\d{2})-(\d{2})", name)
        if m and (today - datetime.date(*map(int, m.groups()))).days > keep_days:
            out.append(name)
    return out

if __name__ == "__main__":
    print(expired(["chat-2026-01-02.log", "chat-2026-12-01.log"], datetime.date(2026, 12, 23)))
