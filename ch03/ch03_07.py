# 3장 수집기는 실패한다 — 코드 7
def test_age_grows():
    old = {"id": "a", "key": "k", "value": 1, "last_ok": 100}
    kept = {**old, "ok": False, "err": "http503"}
    assert kept["last_ok"] == 100      # 덮이면 안 된다
    assert kept["value"] == 1
    assert kept["ok"] is False
