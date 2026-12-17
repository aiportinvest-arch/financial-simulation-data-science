# Capítulo 8 Coherencia entre despliegue y respaldo — code 7
def sane(expected: dict, last_count: int) -> bool:
    return bool(expected) and len(expected) >= last_count * 0.5
