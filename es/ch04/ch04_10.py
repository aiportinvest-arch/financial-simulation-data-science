# Capítulo 4 Vacíos en los datos del mercado coreano — code 10
import os, re, datetime as dt
import requests

BIG = [  # Primer sector grande que coincida, de arriba abajo. El orden cambia el resultado.
    ("Tecnología", ["semiconductor", "electrónic", "pantalla",
                    "software", "equipo eléctrico"]),
    ("Finanzas", ["banco", "valores", "seguro", "tarjeta", "finanz"]),
    ("Salud", ["farmac", "biotec", "médic"]),
    ("Industriales", ["naval", "maquinaria", "construcción", "transporte", "defensa", "eléctric"]),
    ("Consumo discrecional", ["automóvil", "minorista", "juego", "medios"]),
]

def big_sector(name):
    for sector, kws in BIG:
        if any(k in name for k in kws):
            return sector
    return "Otros"

def etf_holdings(max_back=10):
    base = os.environ["ETF_HOLDINGS_URL"]
    today = dt.date.today()
    for k in range(max_back):       # busca los datos del día hábil más reciente
        ymd = (today - dt.timedelta(days=k)).strftime("%Y%m%d")
        r = requests.get(base, params={"date": ymd}, timeout=30)
        rows = r.json().get("list") or [] if r.ok else []
        if len(rows) > 100:         # descarta respuestas medio vacías
            return ymd, rows
    raise SystemExit("No se recibió la composición")

def proxy_weights(rows, industry_of):
    stocks = [x for x in rows
              if re.fullmatch(r"\d{6}", str(x["code"]))
              and x.get("ratio")]
    total = sum(float(x["ratio"]) for x in stocks)  # sin efectivo ni futuros
    out = []
    for x in stocks:
        ind = industry_of.get(x["code"], "")
        out.append({"code": x["code"],
                    "w": float(x["ratio"]) / total,
                    "ind": ind, "sector": big_sector(ind)})
    unclassified = sum(1 for c in out if not c["ind"])
    print("acciones", len(out), "suma antes de normalizar", round(total, 2),
          "sin sector", unclassified)
    return sorted(out, key=lambda c: -c["w"])
