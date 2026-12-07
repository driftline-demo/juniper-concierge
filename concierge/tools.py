"""Tools the concierge can call."""
import datetime as dt


def member_bookings(member_id: str, api) -> list[dict]:
    return api.get(f"/bookings", headers={"X-Member-Id": member_id})
