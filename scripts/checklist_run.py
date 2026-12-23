"""checklist_run.py - ask about each requirement and collect answers."""
def run(requirements, passages_for, ask):
    out = []
    for r in requirements:
        passages = passages_for(r)
        out.append((r, ask(r, passages) if passages else "unclear: nothing found"))
    return out

if __name__ == "__main__":
    print(run(["fire rating stated"], lambda r: [], lambda r, p: "met"))
