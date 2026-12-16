# 3장 수집기는 실패한다 — 코드 8
def thin_reasons(vol7d, spread, days, days_to_expiry):
    rules = [
        ("거래량 부족", vol7d < 1000),
        ("호가 차이 큼", spread > 0.05),
        ("이력 짧음", days < 14),
        ("만기 임박", days_to_expiry < 3),
    ]
    return [name for name, hit in rules if hit]
