"""review.py - cost per active user per month."""
def per_user(hardware, months_of_life, power_month, hours_month, hourly, active_users):
    total = hardware / months_of_life + power_month + hours_month * hourly
    return round(total / max(1, active_users), 2)

if __name__ == "__main__":
    print(per_user(8000, 36, 30, 6, 50, 11))
