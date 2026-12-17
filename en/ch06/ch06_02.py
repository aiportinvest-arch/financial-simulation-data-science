# Chapter 6 A Successful Run Is Not Fresh Data — code 2
from datetime import datetime
from zoneinfo import ZoneInfo

CHECK_TZ = ZoneInfo("America/Phoenix")   # time zone used for judging

def today_for_check():
    return datetime.now(CHECK_TZ).date()
