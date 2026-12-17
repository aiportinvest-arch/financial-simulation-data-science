# Capítulo 8 Coherencia entre despliegue y respaldo — code 14
def mail_line(site: str, result: dict, list_file: str) -> str:
    n_extra = len(result["extra"])
    bad = len(result["missing"]) + len(result["changed"])
    line = f"{site} cotejo del paquete desplegado: {result['line']}"
    if n_extra:
        line += f", archivos sobrantes {n_extra}"
    if bad or n_extra:
        line += f" (lista: {list_file})"
    return line
