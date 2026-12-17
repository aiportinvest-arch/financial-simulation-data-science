# Capítulo 2 Un mapa de los datos públicos — code 3
def revisions(old, new, tol=1e-9):
    """old, new: {fecha de referencia: valor}"""
    changed = {d: (old[d], new[d]) for d in old.keys() & new.keys()
               if abs(old[d] - new[d]) > tol}
    removed = sorted(old.keys() - new.keys())
    added = sorted(new.keys() - old.keys())
    return changed, removed, added

old = {"2026-01": 4.0, "2026-02": 4.2}
new = {"2026-01": 4.0, "2026-02": 4.0, "2026-03": 4.1}
print(revisions(old, new))
