"""secret_scan.py - flag likely secrets before committing."""
import pathlib, re

PATTERN = re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}")

def hits(text):
    return [n for n, line in enumerate(text.splitlines(), 1) if PATTERN.search(line)]

if __name__ == "__main__":
    for p in pathlib.Path(".").glob("*.y*ml"):
        print(p, hits(p.read_text()))
