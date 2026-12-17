# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 3
def hysteresis(score, on=0.6, off=0.4, min_hold=0):
    """Se enciende al superar on y solo se apaga al bajar de off."""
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
