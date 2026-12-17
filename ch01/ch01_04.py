# 1장 1인 운영 시스템 한 바퀴 — 코드 4
import time
import requests

TRANSIENT = {500, 502, 503, 504}

def fetch(url, waits=(2, 6, 18)):
    waited_429 = False
    queue = list(waits)
    while True:
        try:
            r = requests.get(url, timeout=30)
            code = r.status_code
        except (requests.ConnectionError, requests.Timeout):
            r, code = None, 503           # 연결 문제는 일시 오류로
        if code == 200:
            data = r.json()
            if "last_date" not in data:
                raise ValueError("last_date 없음")
            return data
        if code == 429 and not waited_429:
            waited_429 = True
            time.sleep(60)                # 한도 창 길이(원천에 맞춘다)
            continue
        if code not in TRANSIENT or not queue:
            raise RuntimeError(f"fetch failed: {code}")
        time.sleep(queue.pop(0))
