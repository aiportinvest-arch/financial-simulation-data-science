# Capítulo 9 El informe de verificación automática — code 10
from datetime import timedelta

FIELDS = ("area", "name", "level", "cause",
          "observed", "expected", "checked_at")

def normalize(r, now, max_age_h=13):
    missing = [f for f in FIELDS if r.get(f) in (None, "")]
    if missing:
        return {**r, "level": "sin verificar",
                "observed": "casillas vacías: " + ", ".join(missing)}
    if now - r["checked_at"] > timedelta(hours=max_age_h):
        return {**r, "level": "sin verificar",
                "observed": "resultado de verificación viejo"}
    return r

def assemble(results, expected_names, now):
    rows = [normalize(r, now) for r in results]
    got = {r.get("name") for r in rows}
    for name in expected_names - got:      # verificaciones sin ningún resultado
        rows.append({"name": name, "level": "sin verificar",
                     "cause": name, "area": "lotes",
                     "observed": "sin resultado"})
    issues = [r for r in rows
              if r["level"] in ("anomalía", "sin verificar")]
    warns = [r for r in rows if r["level"] in ("atención", "alerta")]
    return rows, issues, warns
