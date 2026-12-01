"""Small command-line demo: python main.py ROOM YYYY-MM-DDTHH:MM MINUTES

Example: python main.py A101 2030-01-15T11:00 121
"""
import sys
from datetime import datetime

from smart_campus.checker import check_availability
from smart_campus.data import BLOCKED_ROOMS, BOOKINGS


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return
    room = sys.argv[1]
    start = datetime.fromisoformat(sys.argv[2])
    minutes = int(sys.argv[3])
    available, message = check_availability(room, start, minutes, BOOKINGS, BLOCKED_ROOMS)
    print("AVAILABLE" if available else "NOT AVAILABLE", "-", message)


if __name__ == "__main__":
    main()
