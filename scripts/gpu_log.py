"""gpu_log.py - turn one nvidia-smi CSV line into a record."""
def parse(line):
    used, total, temp, util = (int(x.strip().split()[0]) for x in line.split(","))
    return {"mem_pct": round(100 * used / total), "temp_c": temp, "util_pct": util}

if __name__ == "__main__":
    print(parse("18432 MiB, 32768 MiB, 71, 93 %"))
