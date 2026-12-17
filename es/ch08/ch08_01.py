# Capítulo 8 Coherencia entre despliegue y respaldo — code 1
import hashlib
import json
from pathlib import Path

SKIP = (".env", ".git/", "__pycache__/", "logs/")

def manifest(root: Path) -> dict:
    """Ruta relativa -> sha256.
    Se crea una vez al desplegar y se guarda junto con el paquete desplegado."""
    out = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not any(s in rel for s in SKIP):
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out

def fingerprint(m: dict) -> str:
    """Toda la tabla de hashes en una sola huella corta.
    Si coincide, no hace falta mirar archivo por archivo."""
    text = json.dumps(m, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]

def compare(expected: dict, live: dict) -> dict:
    missing = sorted(expected.keys() - live.keys())
    extra = sorted(live.keys() - expected.keys())
    changed = sorted(k for k in expected.keys() & live.keys()
                     if expected[k] != live[k])
    ok = len(expected) - len(missing) - len(changed)
    return {"line": f"{ok}/{len(expected)} coinciden",
            "missing": missing, "extra": extra, "changed": changed}
