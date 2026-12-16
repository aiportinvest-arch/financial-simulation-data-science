# 16장 입증 못 함을 결론으로 쓰기 — 코드 3
def years_needed(d, s, z_alpha=1.645, z_beta=0.84):
    """연 차이 d를 추적 오차 s 속에서 잡아내는 데 필요한 햇수."""
    return ((z_alpha + z_beta) * s / d) ** 2
