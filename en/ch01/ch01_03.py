# Chapter 1 A Lap Around a One-Person System — code 3
import json, os, time, datetime as dt
import requests

SOURCES = {  # data name: (env var holding the URL, lag limit in days)
    "eia_hourly_demand": ("EIA_URL", 10),
    "gpr_index": ("GPR_URL", 5),
}
TRANSIENT = {500, 502, 503, 504}

def fetch(url):
    for wait in (2, 6, 18):               # [Principle 1] retry only transient errors
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            return r.json()
        if r.status_code not in TRANSIENT:  # give up at once on 429 and 403
            break
        time.sleep(wait)
    raise RuntimeError(f"fetch failed: {r.status_code}")

def save_atomic(path, obj):               # [Principle 3] atomic replace
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.replace(tmp, path)                 # no half-written file is left behind

def run(today=None):
    today = today or dt.date.today()
    report = []
    for name, (env, max_lag) in SOURCES.items():
        try:
            data = fetch(os.environ[env])
            save_atomic(f"data/{name}.json", data)
            status = "collected"
        except Exception as e:            # [Principle 2] keep the last value
            status = f"collection failed, kept last value ({e})"
            data = json.load(open(f"data/{name}.json"))
        last = dt.date.fromisoformat(data["last_date"])
        lag = (today - last).days         # [Principle 4] judge freshness separately
        stale = " / data stale" if lag > max_lag else ""
        report.append(                    # [Principle 5] one line a person can read
            f"{name}: {status}, lag {lag} days (limit {max_lag} days){stale}")
    return report

if __name__ == "__main__":
    print("\n".join(run()))
