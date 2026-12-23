"""seat_vs_server.py - yearly cost of subscriptions against an owned server."""
def seats(people, monthly_price):
    return people * monthly_price * 12

def server(hardware, years, power_year, hours_month, hourly):
    return hardware / years + power_year + hours_month * 12 * hourly

if __name__ == "__main__":
    print("seats ", seats(14, 30))
    print("server", round(server(8000, 3, 350, 6, 50)))
