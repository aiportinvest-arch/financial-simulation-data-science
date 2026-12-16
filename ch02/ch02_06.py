# 2장 공개 데이터 지도 — 코드 6
LIMIT = 60_000_000

def read_checked(resp):
    blob = resp.read(LIMIT + 1)
    if len(blob) > LIMIT:
        raise ValueError("상한 초과: 잘린 파일은 저장하지 않음")
    return blob

def last_date_csv(blob, col=0):
    lines = blob.decode("utf-8-sig").strip().splitlines()
    if len(lines) < 2:
        raise ValueError("행이 없는 CSV")
    return max(x.split(",")[col] for x in lines[1:] if x)
