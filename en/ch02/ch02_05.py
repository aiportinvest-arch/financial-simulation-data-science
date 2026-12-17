# Chapter 2 A Map of Public Data — code 5
import hashlib, json, datetime as dt, urllib.request

LOG = []
TOTAL = [0]
MAX_TOTAL = 400_000_000   # cap on total bytes per run

def get(url, timeout=60):
    req = urllib.request.Request(
        url, headers={"User-Agent": "research-client"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(60_000_000)   # cap per file

def fetch(name, url, out_dir, last_of=None, dropped=None):
    """last_of: function that reads the last reference date from the content (differs by source)
    dropped: description of unfinished values dropped on purpose (None if none)"""
    try:
        blob = get(url)
        head = blob[:200].lstrip().lower()
        if head.startswith((b"<!doctype", b"<html")):
            raise ValueError("HTML response instead of data")
        TOTAL[0] += len(blob)
        assert TOTAL[0] < MAX_TOTAL, "total cap exceeded"
        (out_dir / name).write_bytes(blob)
        now = dt.datetime.now(dt.timezone.utc)
        LOG.append({
            "file": name, "source": url, "bytes": len(blob),
            "sha256": hashlib.sha256(blob).hexdigest()[:12],
            "retrieved_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "last": last_of(blob) if last_of else None,
            "unfinished_dropped": dropped,
        })
    except Exception as e:
        LOG.append({"file": name, "source": url,
                    "error": str(e)[:160]})

def finish(out_dir):
    (out_dir / "_collection_log.json").write_text(
        json.dumps(LOG, ensure_ascii=False, indent=1),
        encoding="utf-8")
