# Capítulo 6 Que la recolección funcione no significa datos frescos — code 15
def runway_days(dates, today):
    """Cuántos días hacia adelante cubre la lista programada. Si está vacía, 0."""
    ahead = [(d - today).days for d in dates if d >= today]
    return max(ahead, default=0)
