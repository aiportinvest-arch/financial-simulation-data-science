# Chapter 18 Reporting Through Screens and Reports — code 3
try:
    Figure
except NameError:            # when running this file on its own
    from ch18_02 import (Figure, psi_line, range_line,
                         conclusion_figures, model_inputs)

def test_example_never_concludes():
    figs = [Figure(1.0, "%", "example value", "2026-12-14", "hypothetical A"),
            Figure(2.0, "%", "model output", "2026-12-14", "hypothetical B", True),
            Figure(3.0, "%", "model output", "2026-12-14", "hypothetical C")]
    picked = conclusion_figures(figs)
    assert [f.definition for f in picked] == ["hypothetical B"]

test_example_never_concludes()
f = Figure(-27.1, "%", "public data", "2026-12-14", "KOSPI 63-day return")
print(f.line())
print(psi_line("KOSPI 1-month", 4.76))
print(range_line("hypothetical visits", 100, 160, "strict~loose bot criteria"))
for bad in (lambda: setattr(f, "value", 0),
            lambda: model_inputs(["gs10_filled"]),
            lambda: Figure(1, "%", "estimate", "2026-12-14", "x")):
    try:
        bad()
    except Exception as e:
        print(type(e).__name__)
