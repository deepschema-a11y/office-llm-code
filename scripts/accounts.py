"""accounts.py - accounts to remove and to create."""
def compare(staff, accounts):
    staff, accounts = {s.lower() for s in staff}, {a.lower() for a in accounts}
    return {"remove": sorted(accounts - staff), "create": sorted(staff - accounts)}

if __name__ == "__main__":
    print(compare(["priya@mf.example", "tom@mf.example"], ["Priya@mf.example", "old@mf.example"]))
