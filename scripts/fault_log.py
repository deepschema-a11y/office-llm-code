"""fault_log.py - count repeat causes."""
import collections

def repeats(entries, at_least=2):
    c = collections.Counter(e["cause"] for e in entries)
    return [(cause, n) for cause, n in c.most_common() if n >= at_least]

if __name__ == "__main__":
    print(repeats([{"cause": "disk"}, {"cause": "driver"}, {"cause": "disk"}]))
