# Capítulo 1 Una vuelta por un sistema unipersonal — code 3
import json, os, time, datetime as dt
import requests

SOURCES = {  # nombre del dato: (variable de entorno con la URL, días de retraso permitido)
    "eia_hourly_demand": ("EIA_URL", 10),
    "gpr_index": ("GPR_URL", 5),
}
TRANSIENT = {500, 502, 503, 504}

def fetch(url):
    for wait in (2, 6, 18):               # [principio 1] reintentar solo errores temporales
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            return r.json()
        if r.status_code not in TRANSIENT:  # 429 y 403: abandonar de inmediato
            break
        time.sleep(wait)
    raise RuntimeError(f"fetch failed: {r.status_code}")

def save_atomic(path, obj):               # [principio 3] reemplazo atómico
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.replace(tmp, path)                 # no queda un archivo a medias

def run(today=None):
    today = today or dt.date.today()
    report = []
    for name, (env, max_lag) in SOURCES.items():
        try:
            data = fetch(os.environ[env])
            save_atomic(f"data/{name}.json", data)
            status = "recolección exitosa"
        except Exception as e:            # [principio 2] mantener el último valor válido
            status = f"recolección fallida, se mantiene el último valor ({e})"
            data = json.load(open(f"data/{name}.json"))
        last = dt.date.fromisoformat(data["last_date"])
        lag = (today - last).days         # [principio 4] la frescura se evalúa aparte
        stale = " / datos obsoletos" if lag > max_lag else ""
        report.append(                    # [principio 5] una línea legible para una persona
            f"{name}: {status}, retraso {lag} días (permitido {max_lag} días){stale}")
    return report

if __name__ == "__main__":
    print("\n".join(run()))
