# 14장 함정 2 생존자·선행 편향 — 코드 4
def expanding_z(x, min_obs=252):
    """그날까지의 평균·표준편차만으로 표준화한다."""
    m = x.expanding(min_obs).mean()
    s = x.expanding(min_obs).std()
    return (x - m) / s
