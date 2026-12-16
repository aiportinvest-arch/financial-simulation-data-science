# 1장 1인 운영 시스템 한 바퀴 — 코드 3
import json, os, time, datetime as dt
import requests

SOURCES = {  # 자료 이름: (주소를 담은 환경 변수, 허용 지연 일수)
    "eia_hourly_demand": ("EIA_URL", 10),
    "gpr_index": ("GPR_URL", 5),
}
TRANSIENT = {500, 502, 503, 504}

def fetch(url):
    for wait in (2, 6, 18):               # [원칙 1] 일시 오류만 재시도
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            return r.json()
        if r.status_code not in TRANSIENT:  # 429·403은 즉시 포기
            break
        time.sleep(wait)
    raise RuntimeError(f"fetch failed: {r.status_code}")

def save_atomic(path, obj):               # [원칙 3] 원자적 교체
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.replace(tmp, path)                 # 반쪽 파일이 남지 않는다

def run(today=None):
    today = today or dt.date.today()
    report = []
    for name, (env, max_lag) in SOURCES.items():
        try:
            data = fetch(os.environ[env])
            save_atomic(f"data/{name}.json", data)
            status = "수집 성공"
        except Exception as e:            # [원칙 2] 직전 값 유지
            status = f"수집 실패, 직전 값 유지 ({e})"
            data = json.load(open(f"data/{name}.json"))
        last = dt.date.fromisoformat(data["last_date"])
        lag = (today - last).days         # [원칙 4] 신선도는 따로 판정
        stale = " / 자료 낡음" if lag > max_lag else ""
        report.append(                    # [원칙 5] 사람이 읽는 한 줄
            f"{name}: {status}, 지연 {lag}일(허용 {max_lag}일){stale}")
    return report

if __name__ == "__main__":
    print("\n".join(run()))
