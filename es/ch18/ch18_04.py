# Capítulo 18 Comunicar con pantallas e informes — code 4
import re

RULES = [
    (r"PSI.*(?<!aprobado o )reprobado", "se usó aprobado/reprobado para el PSI"),
    (r"sin efecto", "verificar si reescribe 'no demostrado'"),
    (r"aciertos:? ?\d+%", "los aciertos van como 'k de n'"),
    (r"señal de riesgo", "anotar de qué es la alerta y en qué nivel está"),
]

def lint(text):
    out = []
    for no, line in enumerate(text.splitlines(), 1):
        for pattern, why in RULES:
            if re.search(pattern, line):
                out.append((no, why))
    return out

before = """Estado del modelo KOSPI: PSI 4.76 (reprobado). Rendimiento −27.1%.
Rango del 90%: aciertos 67%. Hay señal de riesgo."""
after = """PSI 4.76. Grande (referencia 0.25). No es un dictamen de aprobado o reprobado.
Rango del 90% a 12 meses, aciertos: 8 de 12."""
print(lint(before))
print(lint(after))
