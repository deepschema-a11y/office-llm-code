"""alerts.py - decide which readings need a message."""
LIMITS = {"disk_pct": 85, "gpu_temp_c": 85, "failed_checks": 2, "backup_age_h": 30}

def alerts(readings, limits=LIMITS):
    return [f"{k}={readings[k]}" for k, limit in limits.items() if readings.get(k, 0) > limit]

if __name__ == "__main__":
    print(alerts({"disk_pct": 91, "gpu_temp_c": 70, "backup_age_h": 48}))
