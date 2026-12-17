# Capítulo 1 Una vuelta por un sistema unipersonal — code 4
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
            r, code = None, 503           # los problemas de conexión cuentan como error temporal
        if code == 200:
            data = r.json()
            if "last_date" not in data:
                raise ValueError("falta last_date")
            return data
        if code == 429 and not waited_429:
            waited_429 = True
            time.sleep(60)                # duración de la ventana del límite (ajustar a la fuente)
            continue
        if code not in TRANSIENT or not queue:
            raise RuntimeError(f"fetch failed: {code}")
        time.sleep(queue.pop(0))
