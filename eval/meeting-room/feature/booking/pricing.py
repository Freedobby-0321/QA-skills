HOURLY_RATE = 10000


def price_for(start, end):
    seconds = (end - start).total_seconds()
    if seconds <= 0 or seconds % 3600 != 0:
        raise ValueError("INVALID_RANGE")
    return int(seconds // 3600) * HOURLY_RATE


def member_price(amount):
    return amount * 90 // 100


def refund_amount(amount, start, now):
    """이용 24시간 전까지는 전액, 그 이후 시작 전까지는 50% 환불."""
    hours_left = (start - now).seconds / 3600
    if hours_left >= 24:
        return amount
    return amount // 2
