"""Smart Campus Room Availability Checker.

Acceptance criteria:
  AC1: start time is in the future.
  AC2: duration is > 0 and <= 120 minutes.
  AC3: overlapping bookings are unavailable.
  AC4: blocked room is unavailable.
  AC5: result is clear; bookings remain unchanged.
  AC6: invalid inputs show understandable feedback.
"""
from datetime import datetime, timedelta

MAX_DURATION_MINUTES = 120


def check_availability(room, start, duration_minutes, bookings, blocked_rooms, now=None):
    """Return (available: bool, message: str). Never modifies `bookings`."""
    if now is None:
        now = datetime.now()

    # AC1
    if start <= now:
        return False, "Start time must be in the future."

    # AC2 / AC6
    if duration_minutes <= 0 or duration_minutes > MAX_DURATION_MINUTES:
                return False, (
            f"Duration must be between 1 and {MAX_DURATION_MINUTES} minutes "
            f"(got {duration_minutes})."
        )

    # AC4
    if room in blocked_rooms:
        return False, f"Room {room} is blocked and cannot be booked."

    # AC3 (adjacent intervals are allowed: end == start is not an overlap)
    end = start + timedelta(minutes=duration_minutes)
    for b_room, b_start, b_end in bookings:
        if b_room == room and start < b_end and b_start < end:
            return False, (
                f"Room {room} is already booked from "
                f"{b_start:%H:%M} to {b_end:%H:%M}."
            )

    # AC5
    return True, f"Room {room} is available from {start:%H:%M} to {end:%H:%M}."
