# Capítulo 7 ¿Persona o bot? — code 4
UA = "Mozilla/5.0 Chrome/130"

def R(vid, path, ua=UA, status=200, html=True, ref=False):
    return dict(vid=vid, path=path, ua=ua, status=status,
                html=html, ref_self=ref)

PY = "python-requests/2"
ROWS = [
    R("v1", "/"), R("v1", "/a", ref=True), R("v1", "/b", ref=True),
    R("v1", "/s.css", html=False),
    R("v2", "/"), R("v2", "/s.css", html=False),
    R("v3", "/"), R("v3", "/c"), R("v3", "/s.css", html=False),
    *[R("v4", p, ua=PY) for p in ("/", "/a", "/b", "/c", "/d")],
    R("v5", "/.env", status=404),
    R("v6", "/"), R("v6", "/a", ref=True),
    R("v7", "/", ua=""),
    R("v8", "/b", ref=True), R("v8", "/s.js", html=False),
]

assert len(ROWS) == 20
assert human_range(ROWS, our_ids={"v6"}) == (3, 4)
