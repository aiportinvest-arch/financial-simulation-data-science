# Capítulo 8 Coherencia entre despliegue y respaldo — code 12
from pathlib import Path

def same_ignoring_eol(a: Path, b: Path) -> bool:
    """Para diagnóstico. Verifica si solo difieren los finales de línea."""
    fix = lambda p: p.read_bytes().replace(b"\r\n", b"\n")
    return fix(a) == fix(b)
