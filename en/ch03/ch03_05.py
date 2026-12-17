# Chapter 3 Collectors Fail — code 5
import json, os, random, sys, time, urllib.error, urllib.request

TRANSIENT = (429, 500, 502, 503, 504)
RATE_WAIT = 60        # seconds to wait once after a 429: the source's limit window

class Fatal(Exception):
    pass

def get(url):
    last, waited_429 = None, False
    for wait in (0, 2, 6, 18):
        if last == "http429":
            time.sleep(RATE_WAIT)                         # rate limit: wait for the window to pass
        elif wait:
            time.sleep(wait * random.uniform(0.8, 1.2))   # jitter
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            last = f"http{e.code}"
            if e.code not in TRANSIENT:
                raise Fatal(last)        # 403 etc.: give up at once
            if e.code == 429:
                if waited_429:
                    raise Fatal(last)    # rate limit: wait only once
                waited_429 = True
        except Exception as e:
            last = type(e).__name__      # dropped connection etc.: retry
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
                n_new += 1                       # items newly fetched this run
        except Fatal as e:
            fails.append(
                {"ts": now, "key": spec["key"], "err": str(e)})
            for o in old.values():               # keep the previous value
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
    os.replace(tmp, path)                        # atomic replace
    with open(fail_log, "a", encoding="utf8") as fh:  # append-only
        for x in fails:
            fh.write(json.dumps(x, ensure_ascii=False) + "\n")
