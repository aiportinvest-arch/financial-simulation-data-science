# Capítulo 3 Los recolectores fallan — code 7
def test_age_grows():
    old = {"id": "a", "key": "k", "value": 1, "last_ok": 100}
    kept = {**old, "ok": False, "err": "http503"}
    assert kept["last_ok"] == 100      # no debe sobrescribirse
    assert kept["value"] == 1
    assert kept["ok"] is False
