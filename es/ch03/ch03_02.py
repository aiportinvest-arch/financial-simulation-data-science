# Capítulo 3 Los recolectores fallan — code 2
b = Breaker(); calls = 0
for run in range(6):              # cada 1 hora; la fuente falla siempre
    for spec in range(10):
        t = run * 3600 + spec
        if b.allow(t):
            calls += 4            # solicitud inicial + 3 reintentos
            b.record(False, t)
print(calls)
