# Capítulo 3 Los recolectores fallan — code 8
def thin_reasons(vol7d, spread, days, days_to_expiry):
    rules = [
        ("volumen insuficiente", vol7d < 1000),
        ("diferencial amplio", spread > 0.05),
        ("historial corto", days < 14),
        ("vencimiento inminente", days_to_expiry < 3),
    ]
    return [name for name, hit in rules if hit]
