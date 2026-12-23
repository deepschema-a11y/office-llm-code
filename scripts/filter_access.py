"""filter_access.py - keep only passages the user is allowed to read."""
def allowed(passages, user_groups):
    return [p for p in passages if set(p["groups"]) & set(user_groups)]

if __name__ == "__main__":
    found = [{"id": 1, "groups": ["all"]}, {"id": 2, "groups": ["partners"]}]
    print([p["id"] for p in allowed(found, ["all", "staff"])])
