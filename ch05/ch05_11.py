# 5장 시간을 맞추는 일 — 코드 11
def known_at(vintage, when):
    """vintage 열: ref, pub, value. when 시점에 알던 시계열."""
    seen = vintage[vintage["pub"] <= when].sort_values(["ref", "pub"])
    return seen.groupby("ref")["value"].last()
