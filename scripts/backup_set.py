"""backup_set.py - copy chosen folders into a dated archive."""
import datetime, pathlib, tarfile

def backup(folders, dest, today=None):
    today = today or datetime.date.today()
    out = pathlib.Path(dest) / f"office-ai-{today:%Y%m%d}.tar.gz"
    with tarfile.open(out, "w:gz") as tar:
        for f in folders:
            if pathlib.Path(f).exists():
                tar.add(f, arcname=pathlib.Path(f).name)
    return out

if __name__ == "__main__":
    import tempfile
    d = tempfile.mkdtemp()
    pathlib.Path(d, "cfg").mkdir()
    print(backup([f"{d}/cfg"], d))
