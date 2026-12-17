# Capítulo 3 Los recolectores fallan — code 5
import json, os, random, sys, time, urllib.error, urllib.request

TRANSIENT = (429, 500, 502, 503, 504)
RATE_WAIT = 60        # segundos de la única espera tras un 429: duración de la ventana de la fuente

class Fatal(Exception):
    pass

def get(url):
    last, waited_429 = None, False
    for wait in (0, 2, 6, 18):
        if last == "http429":
            time.sleep(RATE_WAIT)                         # límite: esperar a que pase la ventana
        elif wait:
            time.sleep(wait * random.uniform(0.8, 1.2))   # jitter
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            last = f"http{e.code}"
            if e.code not in TRANSIENT:
                raise Fatal(last)        # 403 y otros: abandonar de inmediato
            if e.code == 429:
                if waited_429:
                    raise Fatal(last)    # límite: se espera una sola vez
                waited_429 = True
        except Exception as e:
            last = type(e).__name__      # conexión cortada y otros: reintentar
    raise Fatal(last or "unknown")

def run(specs, fetch_one, path, fail_log):
    now = int(time.time())
    try:
        with open(path, encoding="utf8") as f:
            old = {x["id"]: x for x in json.load(f)["items"]}
    except Exception:
        old = {}
    items, fails, n_new = [], [], 0
    for spec in specs:
        try:
            for it in fetch_one(spec, get):
                it.update(ok=True, last_ok=now)
                items.append(it)
                n_new += 1                       # elementos nuevos recibidos en esta ejecución
        except Fatal as e:
            fails.append(
                {"ts": now, "key": spec["key"], "err": str(e)})
            for o in old.values():               # mantener el último valor válido
                if o.get("key") == spec["key"]:
                    items.append(
                        {**o, "ok": False, "err": str(e)})
    if n_new == 0 and old:
        sys.exit("all failed; keep previous file")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf8") as f:
        json.dump(
            {"asof": now, "n_fail": len(fails), "items": items},
            f, ensure_ascii=False)
    os.replace(tmp, path)                        # reemplazo atómico
    with open(fail_log, "a", encoding="utf8") as fh:  # solo agregar
        for x in fails:
            fh.write(json.dumps(x, ensure_ascii=False) + "\n")
