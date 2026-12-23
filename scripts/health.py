"""health.py - is the chat page answering, and how fast."""
import sys, time, urllib.request

def check(url, opener=urllib.request.urlopen, timeout=10):
    start = time.perf_counter()
    try:
        with opener(url, timeout=timeout) as resp:
            ok = resp.status == 200
    except OSError:
        ok = False
    return ok, round(time.perf_counter() - start, 2)

if __name__ == "__main__":
    print(check(sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:3000"))
