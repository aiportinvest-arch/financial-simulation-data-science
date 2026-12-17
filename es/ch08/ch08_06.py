# Capítulo 8 Coherencia entre despliegue y respaldo — code 6
def which_deploy(live_fp: str, log_lines):
    """Fechas de los despliegues cuya huella coincide con la actual. Si no hay, lista vacía."""
    rows = (ln.rstrip("\n").split("\t") for ln in log_lines)
    return [when for when, fp, _ in rows if fp == live_fp]
