"""score_answers.py - check answers for required and forbidden phrases."""
def score(answer, must, must_not=()):
    low = answer.lower()
    missing = [m for m in must if m.lower() not in low]
    bad = [b for b in must_not if b.lower() in low]
    return not missing and not bad, missing, bad

if __name__ == "__main__":
    print(score("The notice period is 30 days.", must=["30 days"], must_not=["60 days"]))
