# 2장 공개 데이터 지도 — 코드 5
import hashlib, json, datetime as dt, urllib.request

LOG = []
TOTAL = [0]
MAX_TOTAL = 400_000_000   # 한 번에 받는 합계 상한(바이트)

def get(url, timeout=60):
    req = urllib.request.Request(
        url, headers={"User-Agent": "research-client"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(60_000_000)   # 파일 하나의 상한

def fetch(name, url, out_dir, last_of=None, dropped=None):
    """last_of: 받은 내용에서 마지막 기준일을 읽는 함수(원천마다 다름)
    dropped: 일부러 버린 미완성 값의 설명(없으면 None)"""
    try:
        blob = get(url)
        head = blob[:200].lstrip().lower()
        if head.startswith((b"<!doctype", b"<html")):
            raise ValueError("자료 대신 HTML 응답")
        TOTAL[0] += len(blob)
        assert TOTAL[0] < MAX_TOTAL, "합계 상한 초과"
        (out_dir / name).write_bytes(blob)
        now = dt.datetime.now(dt.timezone.utc)
        LOG.append({
            "file": name, "source": url, "bytes": len(blob),
            "sha256": hashlib.sha256(blob).hexdigest()[:12],
            "retrieved_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "last": last_of(blob) if last_of else None,
            "unfinished_dropped": dropped,
        })
    except Exception as e:
        LOG.append({"file": name, "source": url,
                    "error": str(e)[:160]})

def finish(out_dir):
    (out_dir / "_수집기록.json").write_text(
        json.dumps(LOG, ensure_ascii=False, indent=1),
        encoding="utf-8")
