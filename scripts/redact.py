"""redact.py - mask emails and long numbers before a log is shared."""
import re

def redact(line):
    line = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]", line)
    return re.sub(r"\b\d{6,}\b", "[number]", line)

if __name__ == "__main__":
    print(redact("tom@mf.example asked about account 12345678"))
