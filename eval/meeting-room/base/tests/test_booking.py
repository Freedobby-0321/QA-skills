import unittest
from datetime import datetime

from booking import pricing, service
from booking.store import Store


class Gateway:
    def charge(self, user_id, amount):
        return "ch_1"

    def refund(self, charge_id, amount):
        pass


class BookingTest(unittest.TestCase):
    def test_price(self):
        self.assertEqual(pricing.price_for(datetime(2030, 1, 1, 9), datetime(2030, 1, 1, 11)), 20000)

    def test_same_slot_rejected(self):
        s = Store()
        a, b = datetime(2030, 1, 1, 9), datetime(2030, 1, 1, 10)
        service.create(s, Gateway(), "u1", "r1", a, b)
        with self.assertRaises(ValueError):
            service.create(s, Gateway(), "u2", "r1", a, b)
