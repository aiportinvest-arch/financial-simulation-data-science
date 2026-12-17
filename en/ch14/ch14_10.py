# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 10
def read(store, series, day):
    """The (period, value) series that could actually be seen at day."""
    s = store[(store["series"] == series)
              & (store["available_at"] <= day)]
    s = s.sort_values("available_at")
    return s.groupby("period")["value"].last().sort_index()
