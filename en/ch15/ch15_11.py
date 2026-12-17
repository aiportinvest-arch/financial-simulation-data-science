# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 11
def test_tools():
    # 80 -> 30 -> 80: one whipsaw
    assert whipsaws([.8, .8, .3, .3, .8, .8]) == 1
    # Reversing outside the window does not count
    assert whipsaws([.8, .3] + [.3] * 12 + [.8]) == 0
    # 60/40 with the first asset -10%: turnover about 5.1%
    _, turn, drifted = rebalance([.6, .4], [-.1, 0], [.6, .4])
    assert abs(turn - 0.05106) < 1e-4
    assert abs(drifted.sum() - 1) < 1e-9
    # Between the thresholds, the state is held
    assert hysteresis([.1, .7, .5, .5, .3]) == [0, 1, 1, 1, 0]
