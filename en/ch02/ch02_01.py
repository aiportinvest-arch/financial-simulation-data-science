# Chapter 2 A Map of Public Data — code 1
SPEC = {
    "unrate": {
        "source": "FRED", "code": "UNRATE", "freq": "M",
        "publish_lag_days": 7,     # illustrative value
        "access": "free", "revised": True,
        "max_stale_days": 45,      # illustrative value
    },
}
REQUIRED = {"source", "code", "freq", "publish_lag_days",
            "access", "revised", "max_stale_days"}

for name, row in SPEC.items():
    missing = REQUIRED - row.keys()
    assert not missing, f"{name}: missing fields {missing}"
