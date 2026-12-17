# Chapter 5 Getting the Timing Right — code 11
def known_at(vintage, when):
    """vintage columns: ref, pub, value. The series as known at 'when'."""
    seen = vintage[vintage["pub"] <= when].sort_values(["ref", "pub"])
    return seen.groupby("ref")["value"].last()
