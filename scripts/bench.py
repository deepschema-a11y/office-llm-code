"""bench.py - time to first token and rate from recorded timestamps."""
def rates(sent, first, last, tokens):
    return {"first_token_s": round(first - sent, 2),
            "tokens_per_s": round((tokens - 1) / (last - first), 1) if last > first else None}

if __name__ == "__main__":
    print(rates(sent=0.0, first=1.4, last=11.4, tokens=401))
