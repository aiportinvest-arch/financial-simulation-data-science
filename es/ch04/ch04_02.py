# Capítulo 4 Vacíos en los datos del mercado coreano — code 2
import contextlib, io, os

def quiet_login(login):
    user = os.environ.get("KRX_ID")
    secret = os.environ.get("KRX_PW")
    if not user or not secret:
        raise SystemExit("No hay configuración de inicio de sesión: solo para ejecución manual")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), \
         contextlib.redirect_stderr(buf):
        ok = login(user, secret)
    if not ok:
        raise SystemExit("Falló el inicio de sesión")   # no se vuelve a imprimir el texto capturado
