# Capítulo 9 El informe de verificación automática — code 9
SEVERITY = {"atención": 1, "alerta": 2, "anomalía": 3}   # se mantiene aparte del RANK de la sección 6

def action_list2(issues):
    groups = {}
    for i in issues:
        groups.setdefault(i["cause"], []).append(i)
    out = []
    for items in groups.values():          # mantiene el orden de aparición
        top = max(items, key=lambda x: SEVERITY[x["level"]])
        more = len(items) - 1
        tail = f" (y {more} verificación(es) más con la misma causa)" if more else ""
        out.append((SEVERITY[top["level"]], top["line"] + tail))
    out.sort(key=lambda x: -x[0])          # ordenamiento estable
    return [line for _, line in out]

demo = [  # ejemplo hipotético
    {"cause": "site-x", "level": "atención", "line": "site-x datos con retraso"},
    {"cause": "backup", "level": "anomalía", "line": "desviación del respaldo"},
    {"cause": "site-x", "level": "anomalía", "line": "site-x falló la compilación"},
]
print(action_list2(demo))
# ['site-x falló la compilación (y 1 verificación(es) más con la misma causa)', 'desviación del respaldo']
