# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 3
def as_of(store, day):
    """Rebuild each reference month's value using only what was received by day."""
    seen = store[store["seen_at"] <= day]
    seen = seen.sort_values("seen_at")
    return seen.groupby("period")["value"].last()
