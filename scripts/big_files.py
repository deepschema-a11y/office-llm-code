"""big_files.py - list the largest files under a folder."""
import heapq, pathlib, sys

def largest(root, n=10):
    files = (p for p in pathlib.Path(root).rglob("*") if p.is_file() and not p.is_symlink())
    return heapq.nlargest(n, ((p.stat().st_size, str(p)) for p in files))

if __name__ == "__main__":
    for size, path in largest(sys.argv[1] if len(sys.argv) > 1 else "."):
        print(round(size / 1e9, 3), "GB", path)
