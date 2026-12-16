# 4장 한국 시장 데이터의 빈틈 — 코드 2
import contextlib, io, os

def quiet_login(login):
    user = os.environ.get("KRX_ID")
    secret = os.environ.get("KRX_PW")
    if not user or not secret:
        raise SystemExit("로그인 설정이 없다: 손으로 실행할 때만")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), \
         contextlib.redirect_stderr(buf):
        ok = login(user, secret)
    if not ok:
        raise SystemExit("로그인 실패")   # 가둔 문구는 다시 찍지 않는다
