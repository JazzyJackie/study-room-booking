import pytest

from src.component import Booking, validate


@pytest.mark.parametrize("start,end,people,expected", [
    (660, 720, 3, "approved"),
    (540, 600, 2, "approved"),
    (659, 720, 3, "overlap"),
    (540, 660, 2, "overlap"),
    (610, 620, 1, "overlap"),
    (660, 780, 4, "approved"),
    (660, 781, 4, "too_long"),
    (660, 720, 5, "invalid_group"),
    (660, 720, 0, "invalid_group"),
    (660, 660, 1, "invalid_time"),
    (720, 660, 1, "invalid_time"),
    (-1, 30, 1, "invalid_time"),
    (1380, 1441, 1, "invalid_time"),
    (1380, 1440, 1, "approved"),
    ("11:00", 720, 1, "invalid_time"),
    (660, 720, True, "invalid_group"),
])
def test_room_a(start, end, people, expected):
    existing = [Booking("A", 600, 660, 2)]
    assert validate(Booking("A", start, end, people), existing) == expected


def test_unknown_room():
    assert validate(Booking("X", 600, 660, 2), []) == "unknown_room"


def test_other_room_is_independent():
    assert validate(Booking("B", 600, 660, 2), [Booking("A", 600, 660, 2)]) == "approved"
