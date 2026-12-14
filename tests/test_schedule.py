import logging

from src.component import Booking, DaySchedule


def test_saved_booking_blocks_conflict_but_rejection_leaves_next_slot_free(caplog):
    schedule = DaySchedule()
    with caplog.at_level(logging.INFO, logger="src.component"):
        assert schedule.reserve(Booking("A", 600, 660, 2)) == "approved"
        assert schedule.reserve(Booking("A", 659, 720, 3)) == "overlap"
        assert schedule.reserve(Booking("A", 660, 720, 3)) == "approved"
    assert caplog.messages == [
        "booking_result=approved",
        "booking_result=overlap",
        "booking_result=approved",
    ]
