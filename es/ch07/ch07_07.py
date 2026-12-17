# Capítulo 7 ¿Persona o bot? — code 7
def count_both(rows, old_rule, new_rule):
    """Pasa las mismas filas por las dos reglas a la vez y cuenta las claves únicas."""
    old, new = set(), set()
    for r in rows:
        if old_rule(r):
            old.add(r["vid"])
        if new_rule(r):
            new.add(r["vid"])
    return {"old": len(old), "new": len(new),
            "only_old": len(old - new), "only_new": len(new - old)}
