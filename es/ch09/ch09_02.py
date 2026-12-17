# Capítulo 9 El informe de verificación automática — code 2
from datetime import datetime, timedelta, timezone

def routine_status(last_run, period_h, now, slack=1.5,
                   result_rows=None):
    """Devuelve el juicio junto con el valor observado. Todas las horas en UTC."""
    if last_run is None:
        return ("anomalía", "sin registro de ejecución")
    age = (now - last_run) / timedelta(hours=1)
    if age < 0:
        return ("anomalía", f"última ejecución en el futuro ({age:.1f}h)")
    if age > slack * period_h:
        return ("anomalía", f"transcurrido {age:.1f}h > {slack * period_h:.1f}h")
    if result_rows == 0:
        return ("atención", f"transcurrido {age:.1f}h, resultado 0 filas")
    return ("normal", f"transcurrido {age:.1f}h / período {period_h}h")

now = datetime(2030, 1, 2, 12, tzinfo=timezone.utc)   # hora hipotética
print(routine_status(now - timedelta(hours=20), 13, now))
# ('anomalía', 'transcurrido 20.0h > 19.5h')
