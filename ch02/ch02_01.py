# 2장 공개 데이터 지도 — 코드 1
SPEC = {
    "unrate": {
        "source": "FRED", "code": "UNRATE", "freq": "M",
        "publish_lag_days": 7,     # 설명용 값
        "access": "무료", "revised": True,
        "max_stale_days": 45,      # 설명용 값
    },
}
REQUIRED = {"source", "code", "freq", "publish_lag_days",
            "access", "revised", "max_stale_days"}

for name, row in SPEC.items():
    missing = REQUIRED - row.keys()
    assert not missing, f"{name}: 빠진 칸 {missing}"
