"""concurrency.py - average requests in flight during the busy hour."""
def in_flight(people, requests_each_hour, seconds_each):
    return people * requests_each_hour * seconds_each / 3600

if __name__ == "__main__":
    print(round(in_flight(14, 8, 25), 2))
