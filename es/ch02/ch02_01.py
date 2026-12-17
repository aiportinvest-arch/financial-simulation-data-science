# Capítulo 2 Un mapa de los datos públicos — code 1
SPEC = {
    "unrate": {
        "source": "FRED", "code": "UNRATE", "freq": "M",
        "publish_lag_days": 7,     # valor ilustrativo
        "access": "gratuito", "revised": True,
        "max_stale_days": 45,      # valor ilustrativo
    },
}
REQUIRED = {"source", "code", "freq", "publish_lag_days",
            "access", "revised", "max_stale_days"}

for name, row in SPEC.items():
    missing = REQUIRED - row.keys()
    assert not missing, f"{name}: faltan campos {missing}"
