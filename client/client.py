import urllib.request
import time

WEB_URL = "http://web:5000/"

while True:
    try:
        resp = urllib.request.urlopen(WEB_URL)
        print(f"[client] OK | status={resp.status}", flush=True)
    except Exception as e:
        print(f"[client] ERROR: {e}", flush=True)
    time.sleep(5)