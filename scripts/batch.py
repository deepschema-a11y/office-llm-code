"""batch.py - process items, saving each result so a rerun skips it."""
import json, pathlib

def run(items, work, out):
    path = pathlib.Path(out)
    done = json.loads(path.read_text()) if path.exists() else {}
    for key, value in items.items():
        if key not in done:
            done[key] = work(value)
            path.write_text(json.dumps(done))
    return done

if __name__ == "__main__":
    import tempfile, os
    target = os.path.join(tempfile.mkdtemp(), "out.json")
    print(run({"a": "first report"}, str.upper, target))
