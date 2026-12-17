# Capítulo 8 Coherencia entre despliegue y respaldo — code 9
def to_delete(names, keep=7):
    """Nombres que empiezan con una fecha, como '2026-12-14.tar.gz'.
    Conserva los keep más recientes y devuelve los que se pueden borrar."""
    return sorted(names)[:-keep] if len(names) > keep else []
