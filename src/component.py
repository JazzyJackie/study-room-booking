"""Validate study room requests for one day, using minutes after midnight."""
import logging
from dataclasses import dataclass

CAPACITIES = {"A": 4, "B": 6}
MAX_MINUTES = 120
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Booking:
    room: str
    start: int
    end: int
    people: int


def validate(request: Booking, existing: list[Booking]) -> str:
    """Return the first rejection reason or approval without changing the schedule."""
    if not isinstance(request.room, str) or request.room not in CAPACITIES:
        return "unknown_room"
    start, end = request.start, request.end
    # Reject booleans, which Python otherwise treats as integers.
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= 1440:
        return "invalid_time"
    if end - start > MAX_MINUTES:
        return "too_long"
    if type(request.people) is not int or not 1 <= request.people <= CAPACITIES[request.room]:
        return "invalid_group"
    for slot in existing:
        # The end minute is free for the next group.
        if slot.room == request.room and start < slot.end and slot.start < end:
            return "overlap"
    return "approved"


class DaySchedule:
    """Store approved requests in memory for one day and one process."""

    def __init__(self):
        self._bookings: list[Booking] = []

    def reserve(self, request: Booking) -> str:
        result = validate(request, self._bookings)
        if result == "approved":
            self._bookings.append(request)
        logger.info("booking_result=%s", result)
        return result
