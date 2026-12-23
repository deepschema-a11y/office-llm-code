"""plan_check.py - which parts of the one-page plan are still blank."""
FIELDS = ["purpose", "users", "tasks", "data_rules", "budget", "owner", "deputy", "measure", "review_date"]

def blanks(plan):
    return [f for f in FIELDS if not plan.get(f)]

if __name__ == "__main__":
    print(blanks({"purpose": "private drafting", "users": 14, "owner": "Priya"}))
