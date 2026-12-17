# Capítulo 16 Escribir «no demostrado» como conclusión — code 6
import json

REQUIRED = ("conclusion", "comparacion", "rango", "excepciones", "porque",
            "supuestos", "no_probado", "recomendacion")

def check_report(report: dict) -> list:
    """Devuelve los nombres de las casillas vacías."""
    return [k for k in REQUIRED
            if not str(report.get(k, "")).strip()]

def save_report(path, report):
    missing = check_report(report)
    if missing:
        raise ValueError(f"casillas vacías: {missing}")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
