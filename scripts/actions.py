"""actions.py - pull lines marked ACTION into a table."""
def actions(text):
    rows = []
    for line in text.splitlines():
        if line.upper().startswith("ACTION:"):
            owner, _, task = line[7:].partition("-")
            rows.append((owner.strip() or "unassigned", task.strip()))
    return rows

if __name__ == "__main__":
    print(actions("ACTION: Tom - send drawings\nnotes\nACTION: - book room"))
