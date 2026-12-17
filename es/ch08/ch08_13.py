# Capítulo 8 Coherencia entre despliegue y respaldo — code 13
def prunable(releases, current: str, keep: int = 3):
    """De la lista de versiones con nombre de fecha, las que se pueden borrar."""
    old = sorted(releases)[:-keep] if len(releases) > keep else []
    return [r for r in old if r != current]
