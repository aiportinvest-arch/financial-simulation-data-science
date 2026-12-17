# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 11
def test_tools():
    # 80 -> 30 -> 80: un whipsaw
    assert whipsaws([.8, .8, .3, .3, .8, .8]) == 1
    # Si se revierte fuera de la ventana, no se cuenta
    assert whipsaws([.8, .3] + [.3] * 12 + [.8]) == 0
    # 60/40 con el primer activo en -10%: rotación de alrededor de 5.1%
    _, turn, drifted = rebalance([.6, .4], [-.1, 0], [.6, .4])
    assert abs(turn - 0.05106) < 1e-4
    assert abs(drifted.sum() - 1) < 1e-9
    # Entre los umbrales, el estado se mantiene
    assert hysteresis([.1, .7, .5, .5, .3]) == [0, 1, 1, 1, 0]
