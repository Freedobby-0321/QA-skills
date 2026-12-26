from booking import pricing


def overlaps(store, room, start, end):
    return any(start < b["end"] and end > b["start"]
               for b in store.active_for_room(room))


def create(store, gateway, user_id, room, start, end):
    amount = pricing.price_for(start, end)
    if overlaps(store, room, start, end):
        raise ValueError("SLOT_TAKEN")
    charge_id = gateway.charge(user_id, amount)
    booking = {"id": store.next_id(), "user_id": user_id, "room": room,
               "start": start, "end": end, "amount": amount,
               "charge_id": charge_id, "status": "CONFIRMED"}
    store.save(booking)
    return booking


def cancel(store, gateway, user_id, booking_id):
    booking = store.get(booking_id)
    if booking is None or booking["user_id"] != user_id:
        raise LookupError("NOT_FOUND")
    if booking["status"] != "CONFIRMED":
        raise ValueError("NOT_CANCELLABLE")
    gateway.refund(booking["charge_id"], booking["amount"])
    booking["status"] = "CANCELLED"
    return booking
