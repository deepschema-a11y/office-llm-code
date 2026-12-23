"""where_is.py - list text files that mention a term."""
import pathlib, sys

def mentions(root, term):
    term = term.lower()
    return sorted(str(p) for p in pathlib.Path(root).rglob("*")
                  if p.suffix in {".txt", ".md", ".log", ".json"}
                  and term in p.read_text(errors="replace").lower())

if __name__ == "__main__":
    print(mentions(sys.argv[1] if len(sys.argv) > 1 else ".", "example-client"))
