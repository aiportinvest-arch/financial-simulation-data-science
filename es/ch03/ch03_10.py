# Capítulo 3 Los recolectores fallan — code 10
import json, os, tempfile

def ok_fetch(spec, get):
    yield {"id": spec["key"], "key": spec["key"], "v": 1}

def half_fail(spec, get):
    if spec["key"] == "b":
        raise Fatal("http403")
    yield {"id": spec["key"], "key": spec["key"], "v": 2}

def scenario():
    d = tempfile.mkdtemp()
    path = os.path.join(d, "out.json")
    log = os.path.join(d, "fail.log")
    specs = [{"key": "a"}, {"key": "b"}]
    run(specs, ok_fetch, path, log)        # primer día: todo exitoso
    run(specs, half_fail, path, log)       # segundo día: falla b
    with open(path, encoding="utf8") as f:
        out = json.load(f)
    b = [x for x in out["items"] if x["key"] == "b"][0]
    assert b["ok"] is False and b["v"] == 1   # se mantiene el último valor válido
    assert out["n_fail"] == 1
