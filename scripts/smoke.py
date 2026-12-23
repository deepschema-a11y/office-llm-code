"""smoke.py - run a few fixed questions after an update."""
CASES = [("What is 2 plus 2? Reply with the number.", "4"),
         ("Reply with the word ready.", "ready")]

def smoke(ask, cases=CASES):
    return [q for q, want in cases if want not in ask(q).lower()]

if __name__ == "__main__":
    fake = lambda q: "4" if "2 plus 2" in q else "Ready."
    print(smoke(fake))
