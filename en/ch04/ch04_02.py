# Chapter 4 Gaps in Korean Market Data — code 2
import contextlib, io, os

def quiet_login(login):
    user = os.environ.get("KRX_ID")
    secret = os.environ.get("KRX_PW")
    if not user or not secret:
        raise SystemExit("No login settings: run by hand only")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), \
         contextlib.redirect_stderr(buf):
        ok = login(user, secret)
    if not ok:
        raise SystemExit("Login failed")   # do not print the captured text again
