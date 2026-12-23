"""speed_ceiling.py - upper bound on single-user generation speed."""
def tokens_per_second(bandwidth_gb_s, weights_gb):
    return bandwidth_gb_s / weights_gb

if __name__ == "__main__":
    for name, bw in [("32 GB desktop GPU", 1792), ("128 GB unified box", 273)]:
        print(name, round(tokens_per_second(bw, 18)))
