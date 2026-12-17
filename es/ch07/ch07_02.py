# Capítulo 7 ¿Persona o bot? — code 2
import hashlib
import hmac

def visitor_key(secret_of_day: bytes, ip: str, ua: str) -> str:
    msg = f"{ip}\n{ua}".encode("utf-8")
    return hmac.new(secret_of_day, msg, hashlib.sha256).hexdigest()[:16]
