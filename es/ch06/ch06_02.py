# Capítulo 6 Que la recolección funcione no significa datos frescos — code 2
from datetime import datetime
from zoneinfo import ZoneInfo

CHECK_TZ = ZoneInfo("America/Phoenix")   # zona horaria de referencia para evaluar

def today_for_check():
    return datetime.now(CHECK_TZ).date()
