"""Fictional sample data for the Smart Campus Room Availability Checker.

All rooms and bookings below are invented for teaching purposes.
"""
from datetime import datetime

ROOMS = ["A101", "A102", "B201", "LAB-1"]

# Rooms that are blocked (e.g. maintenance) and can never be booked.
BLOCKED_ROOMS = {"LAB-1"}

# Existing bookings: (room, start, end)
BOOKINGS = [
    ("A101", datetime(2030, 1, 15, 9, 0), datetime(2030, 1, 15, 10, 30)),
    ("A101", datetime(2030, 1, 15, 13, 0), datetime(2030, 1, 15, 14, 0)),
    ("B201", datetime(2030, 1, 15, 10, 0), datetime(2030, 1, 15, 12, 0)),
]
