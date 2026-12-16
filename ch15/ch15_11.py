# 15장 함정 3 비용·회전·국면 — 코드 11
def test_tools():
    # 80 -> 30 -> 80: 한 번의 휩쏘
    assert whipsaws([.8, .8, .3, .3, .8, .8]) == 1
    # 창 밖에서 되돌리면 세지 않는다
    assert whipsaws([.8, .3] + [.3] * 12 + [.8]) == 0
    # 60/40에서 앞 자산 -10%: 회전 약 5.1%
    _, turn, drifted = rebalance([.6, .4], [-.1, 0], [.6, .4])
    assert abs(turn - 0.05106) < 1e-4
    assert abs(drifted.sum() - 1) < 1e-9
    # 문턱 사이에서는 상태가 유지된다
    assert hysteresis([.1, .7, .5, .5, .3]) == [0, 1, 1, 1, 0]
