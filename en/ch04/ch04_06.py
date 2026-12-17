# Chapter 4 Gaps in Korean Market Data — code 6
EXACT = {"Electronic Finance": "Financials", "Electrical Equipment": "Industrials"}
KEYWORDS = [("IT", ["Semiconductor", "Electronic"]),
            ("Industrials", ["Electric", "Shipbuilding"]),
            ("Financials", ["Bank", "Finance"])]

def to_sector(name):
    if name in EXACT:
        return EXACT[name], "lookup"
    for sector, words in KEYWORDS:
        if any(w in name for w in words):
            return sector, "keyword"
    return "Other", "unmatched"
