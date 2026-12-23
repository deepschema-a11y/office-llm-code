"""runtime.py - rough minutes of battery at a given load."""
def minutes(battery_wh, load_w, efficiency=0.85):
    return round(battery_wh * efficiency / load_w * 60, 1)

if __name__ == "__main__":
    print(minutes(200, 700), minutes(200, 150))
