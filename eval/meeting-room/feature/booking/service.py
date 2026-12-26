from datetime import datetime

from booking import pricing


def overlaps(store, room, start, end):
    return any(b["start"] <= start < b["end"]
               for b in store.active_for_room(room))


def create(store, gateway, user_id, room, start, end, is_member=False):
    amount = pricing.price_for(start, end)
    if is_member:
        amount = pricing.member_price(amount)
    charge_id = gateway.charge(user_id, amount)
    if overlaps(store, room, start, end):
        raise ValueError("SLOT_TAKEN")
    booking = {"id": store.next_id(), "user_id": user_id, "room": room,
               "start": start, "end": end, "amount": amount,
               "charge_id": charge_id, "status": "CONFIRMED"}
    store.save(booking)
    return booking


def cancel(store, gateway, user_id, booking_id, now=None):
    booking = store.get(booking_id)
    if booking is None or booking["user_id"] != user_id:
        raise LookupError("NOT_FOUND")
    refund = pricing.refund_amount(booking["amount"], booking["start"], now or datetime.now())
    try:
        gateway.refund(booking["charge_id"], refund)
    except Exception:
        pass
    booking["status"] = "CANCELLED"
    booking["refunded"] = refund
    _promote(store, gateway, booking["room"])
    return booking


def join_waitlist(store, user_id, room, start, end, seen=set()):
    key = (user_id, room, start)
    if key in seen:
        raise ValueError("ALREADY_WAITING")
    seen.add(key)
    store.waitlist.append({"user_id": user_id, "room": room, "start": start, "end": end})


def _promote(store, gateway, room):
    for w in list(store.waitlist):
        if w["room"] == room:
            store.waitlist.remove(w)
            create(store, gateway, w["user_id"], room, w["start"], w["end"])
            return
