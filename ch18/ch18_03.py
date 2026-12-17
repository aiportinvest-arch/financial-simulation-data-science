# 18장 화면과 리포트로 전하기 — 코드 3
try:
    Figure
except NameError:            # 이 파일만 따로 실행할 때
    from ch18_02 import (Figure, psi_line, range_line,
                         conclusion_figures, model_inputs)

def test_example_never_concludes():
    figs = [Figure(1.0, "%", "예시 값", "2026-12-14", "가상 A"),
            Figure(2.0, "%", "모형 계산", "2026-12-14", "가상 B", True),
            Figure(3.0, "%", "모형 계산", "2026-12-14", "가상 C")]
    picked = conclusion_figures(figs)
    assert [f.definition for f in picked] == ["가상 B"]

test_example_never_concludes()
f = Figure(-27.1, "%", "공개 자료", "2026-12-14", "KOSPI 63일 수익률")
print(f.line())
print(psi_line("KOSPI 1개월", 4.76))
print(range_line("가상 방문 수", 100, 160, "엄격~느슨 봇 기준"))
for bad in (lambda: setattr(f, "value", 0),
            lambda: model_inputs(["gs10_filled"]),
            lambda: Figure(1, "%", "추정", "2026-12-14", "x")):
    try:
        bad()
    except Exception as e:
        print(type(e).__name__)
