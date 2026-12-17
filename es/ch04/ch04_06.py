# Capítulo 4 Vacíos en los datos del mercado coreano — code 6
EXACT = {"finanzas electrónicas": "Finanzas", "equipo eléctrico": "Industriales"}
KEYWORDS = [("Tecnología", ["semiconductor", "electrónic"]),
            ("Industriales", ["eléctric", "naval"]),
            ("Finanzas", ["banco", "finanz"])]

def to_sector(name):
    if name in EXACT:
        return EXACT[name], "tabla"
    for sector, words in KEYWORDS:
        if any(w in name for w in words):
            return sector, "palabra clave"
    return "Otros", "sin coincidencia"
