"""triage_slow.py - first guess from a few readings."""
def guess(r):
    if r["queued"] > 3:
        return "busy: look for one heavy user or job"
    if r["gpu_mem_pct"] > 97:
        return "memory full: context or parallel setting too high"
    if r["gpu_temp_c"] > 83:
        return "hot: check fans and room"
    return "check recent changes and logs"

if __name__ == "__main__":
    print(guess({"queued": 0, "gpu_mem_pct": 99, "gpu_temp_c": 60}))
