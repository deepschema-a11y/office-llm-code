"""ratelimit.py - a token bucket per user."""
class Bucket:
    def __init__(self, capacity=5, per_second=0.2):
        self.capacity, self.rate, self.state = capacity, per_second, {}

    def allow(self, user, now):
        tokens, last = self.state.get(user, (self.capacity, now))
        tokens = min(self.capacity, tokens + (now - last) * self.rate)
        ok = tokens >= 1
        self.state[user] = (tokens - ok, now)
        return ok

if __name__ == "__main__":
    b = Bucket(capacity=2)
    print([b.allow("tom", t) for t in (0, 1, 2, 10)])
