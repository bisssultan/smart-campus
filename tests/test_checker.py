import copy
import unittest
from datetime import datetime

from smart_campus.checker import check_availability
from smart_campus.data import BLOCKED_ROOMS, BOOKINGS

NOW = datetime(2030, 1, 1, 8, 0)


def check(room, start, minutes):
    return check_availability(room, start, minutes, BOOKINGS, BLOCKED_ROOMS, now=NOW)


class TestAvailability(unittest.TestCase):
    def test_free_room_is_available(self):
        ok, _ = check("A102", datetime(2030, 1, 15, 9, 0), 60)
        self.assertTrue(ok)

    def test_start_in_past_rejected(self):  # AC1
        ok, msg = check("A102", datetime(2029, 12, 31, 9, 0), 60)
        self.assertFalse(ok)
        self.assertIn("future", msg)

    def test_duration_zero_rejected(self):  # AC2
        ok, _ = check("A102", datetime(2030, 1, 15, 9, 0), 0)
        self.assertFalse(ok)

    def test_duration_120_allowed(self):  # AC2 boundary
        ok, _ = check("A102", datetime(2030, 1, 15, 9, 0), 120)
        self.assertTrue(ok)

    def test_overlap_rejected(self):  # AC3
        ok, _ = check("A101", datetime(2030, 1, 15, 10, 0), 60)
        self.assertFalse(ok)

    def test_adjacent_interval_allowed(self):  # AC3 edge
        ok, _ = check("A101", datetime(2030, 1, 15, 10, 30), 60)
        self.assertTrue(ok)

    def test_blocked_room_rejected(self):  # AC4
        ok, msg = check("LAB-1", datetime(2030, 1, 15, 9, 0), 30)
        self.assertFalse(ok)
        self.assertIn("blocked", msg)

    def test_bookings_unchanged(self):  # AC5
        before = copy.deepcopy(BOOKINGS)
        check("A102", datetime(2030, 1, 15, 9, 0), 60)
        check("A101", datetime(2030, 1, 15, 10, 0), 60)
        self.assertEqual(BOOKINGS, before)


if __name__ == "__main__":
    unittest.main()
