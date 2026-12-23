"""rent_or_buy.py - months until buying beats renting."""
def months(purchase, own_monthly, rent_hourly, hours_month):
    saving = rent_hourly * hours_month - own_monthly
    return None if saving <= 0 else round(purchase / saving, 1)

if __name__ == "__main__":
    print(months(8000, 40, 2.0, 200))
