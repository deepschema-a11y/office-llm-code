"""usage.py - weekly active users and requests from a log."""
import collections

def weekly(events):
    users, count = collections.defaultdict(set), collections.Counter()
    for week, user in events:
        users[week].add(user)
        count[week] += 1
    return {w: (len(users[w]), count[w]) for w in sorted(users)}

if __name__ == "__main__":
    print(weekly([(50, "tom"), (50, "tom"), (50, "priya"), (51, "priya")]))
