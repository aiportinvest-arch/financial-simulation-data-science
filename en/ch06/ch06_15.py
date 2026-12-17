# Chapter 6 A Successful Run Is Not Fresh Data — code 15
def runway_days(dates, today):
    """How many days ahead the schedule list covers. 0 if empty."""
    ahead = [(d - today).days for d in dates if d >= today]
    return max(ahead, default=0)
