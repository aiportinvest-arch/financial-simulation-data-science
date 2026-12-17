# Capítulo 18 Comunicar con pantallas e informes — code 3
try:
    Figure
except NameError:            # al ejecutar solo este archivo
    from ch18_02 import (Figure, psi_line, range_line,
                         conclusion_figures, model_inputs)

def test_example_never_concludes():
    figs = [Figure(1.0, "%", "valor de ejemplo", "2026-12-14", "hipotético A"),
            Figure(2.0, "%", "cálculo del modelo", "2026-12-14", "hipotético B", True),
            Figure(3.0, "%", "cálculo del modelo", "2026-12-14", "hipotético C")]
    picked = conclusion_figures(figs)
    assert [f.definition for f in picked] == ["hipotético B"]

test_example_never_concludes()
f = Figure(-27.1, "%", "dato público", "2026-12-14", "Rendimiento de 63 días del KOSPI")
print(f.line())
print(psi_line("KOSPI a 1 mes", 4.76))
print(range_line("Visitas hipotéticas", 100, 160, "criterio de bots estricto a flexible"))
for bad in (lambda: setattr(f, "value", 0),
            lambda: model_inputs(["gs10_filled"]),
            lambda: Figure(1, "%", "estimación", "2026-12-14", "x")):
    try:
        bad()
    except Exception as e:
        print(type(e).__name__)
