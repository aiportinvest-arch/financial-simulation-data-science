# Capítulo 4 Vacíos en los datos del mercado coreano — code 5
import itertools

def assign(name, rules):
    for sector, kws in rules:
        if any(k in name for k in kws):
            return sector
    return "Otros"

def order_sensitive(names, rules):
    """Encuentra los subsectores cuyo sector cambia según el orden."""
    seen = {n: set() for n in names}
    for order in itertools.permutations(rules):
        for n in names:
            seen[n].add(assign(n, order))
    return {n: s for n, s in seen.items() if len(s) > 1}
