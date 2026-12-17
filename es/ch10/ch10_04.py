# Capítulo 10 ¿Cómo definir una caída brusca? — code 4
SPEC = {                        # se guarda antes de ver los resultados
    "horizon": 21,
    "drop": [-0.05, -0.07, -0.10],
    "basis": "cierre mínimo de t+1..t+h frente a close_t",
    "price": "cierre ajustado por divisiones y dividendos",
    "episode_gap": 21,
    "null": ["shift(min=63, n=500)", "ar1(n=1000)"],
    "report": "los tres umbrales van en la tabla",
    "pass": "los tres umbrales superan el cuantil 97.5% de AR",
}
