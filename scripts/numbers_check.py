"""numbers_check.py - numbers in the draft that are absent from the notes."""
import re

def unsupported(draft, notes):
    found = lambda t: set(re.findall(r"\d+(?:[.,]\d+)?", t))
    return sorted(found(draft) - found(notes))

if __name__ == "__main__":
    print(unsupported("Fee 4500, due in 14 days.", "fee 4500, payment terms 30 days"))
