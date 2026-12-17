# Chapter 4 Gaps in Korean Market Data — code 10
import os, re, datetime as dt
import requests

BIG = [  # first matching broad sector, from the top. Order changes the result.
    ("IT", ["Semiconductor", "Electronic", "Display",
            "Software", "Electrical Equipment"]),
    ("Financials", ["Bank", "Securities", "Insurance", "Card", "Finance"]),
    ("Health Care", ["Pharma", "Bio", "Medical"]),
    ("Industrials", ["Shipbuilding", "Machinery", "Construction", "Transport", "Defense", "Electric"]),
    ("Consumer Discretionary", ["Automobile", "Retail", "Game", "Media"]),
]

def big_sector(name):
    for sector, kws in BIG:
        if any(k in name for k in kws):
            return sector
    return "Other"

def etf_holdings(max_back=10):
    base = os.environ["ETF_HOLDINGS_URL"]
    today = dt.date.today()
    for k in range(max_back):       # find the most recent business day's data
        ymd = (today - dt.timedelta(days=k)).strftime("%Y%m%d")
        r = requests.get(base, params={"date": ymd}, timeout=30)
        rows = r.json().get("list") or [] if r.ok else []
        if len(rows) > 100:         # discard half-empty replies
            return ymd, rows
    raise SystemExit("Could not get holdings")

def proxy_weights(rows, industry_of):
    stocks = [x for x in rows
              if re.fullmatch(r"\d{6}", str(x["code"]))
              and x.get("ratio")]
    total = sum(float(x["ratio"]) for x in stocks)  # excludes cash and futures
    out = []
    for x in stocks:
        ind = industry_of.get(x["code"], "")
        out.append({"code": x["code"],
                    "w": float(x["ratio"]) / total,
                    "ind": ind, "sector": big_sector(ind)})
    unclassified = sum(1 for c in out if not c["ind"])
    print("stocks", len(out), "total before normalizing", round(total, 2),
          "unclassified", unclassified)
    return sorted(out, key=lambda c: -c["w"])
