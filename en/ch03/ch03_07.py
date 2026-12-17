# Chapter 3 Collectors Fail — code 7
def test_age_grows():
    old = {"id": "a", "key": "k", "value": 1, "last_ok": 100}
    kept = {**old, "ok": False, "err": "http503"}
    assert kept["last_ok"] == 100      # must not be overwritten
    assert kept["value"] == 1
    assert kept["ok"] is False
