"""power_cost.py - yearly electricity for a server."""
def yearly(idle_w, load_w, load_hours_day, price_kwh):
    kwh_day = (load_w * load_hours_day + idle_w * (24 - load_hours_day)) / 1000
    return kwh_day * 365 * price_kwh

if __name__ == "__main__":
    print(round(yearly(80, 750, 3, 0.25)))
