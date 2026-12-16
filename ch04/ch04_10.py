# 4장 한국 시장 데이터의 빈틈 — 코드 10
import os, re, datetime as dt
import requests

BIG = [  # 위에서부터 처음 맞는 큰 업종. 순서가 결과를 바꾼다.
    ("정보기술", ["반도체", "전자", "디스플레이",
                 "소프트웨어", "전기장비"]),
    ("금융", ["은행", "증권", "보험", "카드", "금융"]),
    ("헬스케어", ["제약", "바이오", "의료"]),
    ("산업재", ["조선", "기계", "건설", "운송", "방위", "전기"]),
    ("경기소비재", ["자동차", "유통", "게임", "미디어"]),
]

def big_sector(name):
    for sector, kws in BIG:
        if any(k in name for k in kws):
            return sector
    return "기타"

def etf_holdings(max_back=10):
    base = os.environ["ETF_HOLDINGS_URL"]
    today = dt.date.today()
    for k in range(max_back):       # 가장 최근 영업일 자료를 찾는다
        ymd = (today - dt.timedelta(days=k)).strftime("%Y%m%d")
        r = requests.get(base, params={"date": ymd}, timeout=30)
        rows = r.json().get("list") or [] if r.ok else []
        if len(rows) > 100:         # 반쯤 빈 응답은 버린다
            return ymd, rows
    raise SystemExit("구성내역을 받지 못함")

def proxy_weights(rows, industry_of):
    stocks = [x for x in rows
              if re.fullmatch(r"\d{6}", str(x["code"]))
              and x.get("ratio")]
    total = sum(float(x["ratio"]) for x in stocks)  # 현금·선물 제외
    out = []
    for x in stocks:
        ind = industry_of.get(x["code"], "")
        out.append({"code": x["code"],
                    "w": float(x["ratio"]) / total,
                    "ind": ind, "sector": big_sector(ind)})
    unclassified = sum(1 for c in out if not c["ind"])
    print("종목", len(out), "정규화 전 합계", round(total, 2),
          "미분류", unclassified)
    return sorted(out, key=lambda c: -c["w"])
