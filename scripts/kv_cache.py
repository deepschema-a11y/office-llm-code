"""kv_cache.py - rough cache size per conversation."""
def gigabytes(layers, heads_kv, head_dim, tokens, bytes_per=2):
    return 2 * layers * heads_kv * head_dim * tokens * bytes_per / 1e9

if __name__ == "__main__":
    for tokens in (8_000, 32_000, 128_000):
        print(tokens, round(gigabytes(48, 8, 128, tokens), 2), "GB")
