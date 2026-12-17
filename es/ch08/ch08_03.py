# Capítulo 8 Coherencia entre despliegue y respaldo — code 3
import hashlib
from pathlib import Path

def file_hash(p: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()
