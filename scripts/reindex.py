"""reindex.py - which files are new, changed or gone."""
def plan(on_disk, indexed):
    return {"add": sorted(set(on_disk) - set(indexed)),
            "update": sorted(k for k in set(on_disk) & set(indexed) if on_disk[k] != indexed[k]),
            "delete": sorted(set(indexed) - set(on_disk))}

if __name__ == "__main__":
    print(plan({"a": "h1", "b": "h2"}, {"b": "old", "c": "h3"}))
