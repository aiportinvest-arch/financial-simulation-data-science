# Chapter 18 Reporting Through Screens and Reports — code 1
def alarm(flags, on=3, off=5):
    """flags: 0/1 in date order (1 = above threshold). Returns: alarm state per day."""
    state, up, down, out = 0, 0, 0, []
    for v in flags:
        up = up + 1 if v else 0
        down = 0 if v else down + 1
        if not state and up >= on:
            state = 1
        elif state and down >= off:
            state = 0
        out.append(state)
    return out
