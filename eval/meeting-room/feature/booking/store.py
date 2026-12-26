import itertools


class Store:
    def __init__(self):
        self.bookings = {}
        self.waitlist = []
        self._ids = itertools.count(1)

    def next_id(self):
        return "B%d" % next(self._ids)

    def save(self, booking):
        self.bookings[booking["id"]] = booking

    def get(self, booking_id):
        return self.bookings.get(booking_id)

    def active_for_room(self, room):
        return [b for b in self.bookings.values()
                if b["room"] == room and b["status"] == "CONFIRMED"]

    def for_user(self, user_id):
        return [b for b in self.bookings.values() if b["user_id"] == user_id]
