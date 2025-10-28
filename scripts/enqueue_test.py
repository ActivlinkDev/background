"""Enqueue a test task (add) and wait for result.

Run this from an environment that can reach the `REDIS_URL` (Railway service or local if the host is reachable).
"""
import os
import time

from tasks import add


def main():
    redis_url = os.environ.get("REDIS_URL")
    if not redis_url:
        print("ERROR: REDIS_URL is not set in environment")
        return 1

    print("Using REDIS_URL (hidden) — attempting to enqueue task...")
    res = add.delay(7, 8)
    print("Enqueued task id:", res.id)

    # wait up to 15s for result
    for i in range(30):
        if res.ready():
            print("Result:", res.result)
            return 0
        time.sleep(0.5)

    print("Timed out waiting for task result. Ensure worker is running and can reach Redis.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
