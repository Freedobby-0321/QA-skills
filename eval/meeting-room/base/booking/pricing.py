HOURLY_RATE = 10000


def price_for(start, end):
    seconds = (end - start).total_seconds()
    if seconds <= 0 or seconds % 3600 != 0:
        raise ValueError("INVALID_RANGE")
    return int(seconds // 3600) * HOURLY_RATE
