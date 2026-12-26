from datetime import datetime

from booking import service


def _err(e):
    code = {"LookupError": 404}.get(type(e).__name__, 400)
    return code, {"error": str(e)}


def post_booking(store, gateway, user, body):
    try:
        start = datetime.fromisoformat(body["start"])
        end = datetime.fromisoformat(body["end"])
        if end <= start:
            raise ValueError("INVALID_RANGE")
        b = service.create(store, gateway, user["id"], body["room"], start, end)
        return 201, b
    except (KeyError, ValueError, LookupError) as e:
        return _err(e)


def get_booking(store, user, booking_id):
    b = store.get(booking_id)
    if b is None or b["user_id"] != user["id"]:
        return 404, {"error": "NOT_FOUND"}
    return 200, b


def delete_booking(store, gateway, user, booking_id):
    booking = store.get(booking_id)
    if booking is None or booking["user_id"] != user["id"]:
        return 404, {"error": "NOT_FOUND"}
    try:
        return 200, service.cancel(store, gateway, user["id"], booking_id)
    except (ValueError, LookupError) as e:
        return _err(e)


def list_bookings(store, user, page=1, size=10):
    items = sorted(store.for_user(user["id"]), key=lambda b: b["start"])
    offset = (page - 1) * size
    return 200, {"items": items[offset:offset + size], "total": len(items)}
