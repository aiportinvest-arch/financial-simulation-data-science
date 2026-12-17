# Chapter 16 Writing "Not Shown" as a Conclusion — code 2
def interval_verdict(low, high, delta):
    """Interval [low, high] of the difference (candidate - current) and ignorable band delta."""
    if low > delta:
        return "consider adopting"
    if high < 0 and low < -delta:
        return "worse"
    if -delta < low and high < delta:
        return "no effect"
    return "not shown"
