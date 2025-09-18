import datetime
import os
import time

import requests

TARGET_URL = "http://localhost:8427/select/logsql/query?limit=1&query=foo"
REQ_TIMEOUT_SECONDS = 60.0
REQ_INTERVAL_SECONDS = 1.0

session = requests.Session()


def ts():
    return datetime.datetime.utcnow().isoformat() + "Z"


print("timestamp,elapsed_ms,status_code", flush=True)
while True:
    t0 = time.monotonic()
    status = None
    body = None
    try:
        r = session.get(TARGET_URL, timeout=REQ_TIMEOUT_SECONDS)
        status = r.status_code
        body = r.text
        r.close()
    except requests.RequestException:
        status = 0
    elapsed_ms = int((time.monotonic() - t0) * 1000)
    print(f"Request took {elapsed_ms}ms, status: {status}, body: '{body}'", flush=True)
    time.sleep(REQ_INTERVAL_SECONDS)
