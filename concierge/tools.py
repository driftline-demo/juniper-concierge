"""Tools the concierge can call."""
import datetime as dt

CANCELLATION_WINDOW = dt.timedelta(hours=48)


def member_bookings(member_id: str, api) -> list[dict]:
    return api.get(f"/bookings", headers={"X-Member-Id": member_id})


def cancellation_deadline(booking: dict) -> dt.datetime:
    """Last moment the member can cancel this booking for free."""
    return dt.datetime.fromisoformat(booking["start"]) - CANCELLATION_WINDOW
