# 15장 함정 3 비용·회전·국면 — 코드 3
def hysteresis(score, on=0.6, off=0.4, min_hold=0):
    """on을 넘으면 켜고 off 아래로 내려가야 끈다."""
    state, age, out = 0, 10**9, []
    for x in score:
        want = state
        if x > on:
            want = 1
        elif x < off:
            want = 0
        if want != state and age >= min_hold:
            state, age = want, 0
        out.append(state)
        age += 1
    return out
