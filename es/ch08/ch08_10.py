# Capítulo 8 Coherencia entre despliegue y respaldo — code 10
import tarfile
from pathlib import Path

def check_backup(path: Path, prev_size: int, min_files: int):
    size = path.stat().st_size
    if size == 0 or size < prev_size * 0.5:
        return f"tamaño anómalo: {size}"
    with tarfile.open(path) as tar:
        n = sum(1 for m in tar if m.isfile())
    return "verificado" if n >= min_files else f"faltan archivos: {n}"
