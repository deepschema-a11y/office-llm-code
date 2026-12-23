"""model_hash.py - record a SHA-256 for each model file."""
import hashlib, pathlib, sys

def digest(path, block=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(block):
            h.update(chunk)
    return h.hexdigest()

if __name__ == "__main__":
    for name in sys.argv[1:] or [__file__]:
        print(digest(name), pathlib.Path(name).name)
