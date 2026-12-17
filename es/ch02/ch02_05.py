# Capítulo 2 Un mapa de los datos públicos — code 5
import hashlib, json, datetime as dt, urllib.request

LOG = []
TOTAL = [0]
MAX_TOTAL = 400_000_000   # tope total por ejecución (bytes)

def get(url, timeout=60):
    req = urllib.request.Request(
        url, headers={"User-Agent": "research-client"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(60_000_000)   # tope por archivo

def fetch(name, url, out_dir, last_of=None, dropped=None):
    """last_of: función que lee la última fecha de referencia del contenido (distinta en cada fuente)
    dropped: descripción del valor incompleto descartado a propósito (None si no hay)"""
    try:
        blob = get(url)
        head = blob[:200].lstrip().lower()
        if head.startswith((b"<!doctype", b"<html")):
            raise ValueError("respuesta HTML en lugar de datos")
        TOTAL[0] += len(blob)
        assert TOTAL[0] < MAX_TOTAL, "se superó el tope total"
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
    (out_dir / "_registro_recoleccion.json").write_text(
        json.dumps(LOG, ensure_ascii=False, indent=1),
        encoding="utf-8")
