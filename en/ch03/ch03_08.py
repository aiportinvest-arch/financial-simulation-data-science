# Chapter 3 Collectors Fail — code 8
def thin_reasons(vol7d, spread, days, days_to_expiry):
    rules = [
        ("low volume", vol7d < 1000),
        ("wide spread", spread > 0.05),
        ("short history", days < 14),
        ("near expiry", days_to_expiry < 3),
    ]
    return [name for name, hit in rules if hit]
