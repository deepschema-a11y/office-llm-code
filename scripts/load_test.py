"""load_test.py - run a function from several workers and report timings."""
import statistics, time
from concurrent.futures import ThreadPoolExecutor

def run(call, users, per_user):
    def one(_):
        start = time.perf_counter()
        call()
        return time.perf_counter() - start
    with ThreadPoolExecutor(users) as pool:
        times = sorted(pool.map(one, range(users * per_user)))
    return {"median": statistics.median(times), "worst": times[-1]}

if __name__ == "__main__":
    print(run(lambda: time.sleep(0.01), users=3, per_user=4))
