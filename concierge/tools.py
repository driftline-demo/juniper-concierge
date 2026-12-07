"""Tools the concierge can call."""
import datetime as dt

CANCELLATION_WINDOW = dt.timedelta(hours=24)


def member_bookings(member_id: str, api) -> list[dict]:
    return api.get(f"/bookings", headers={"X-Member-Id": member_id})


def cancellation_deadline(booking: dict) -> dt.datetime:
    """Last moment the member can cancel this booking for free."""
    return dt.datetime.fromisoformat(booking["start"]) - CANCELLATION_WINDOW


def handover_to_community(member_id: str, request: str, inbox) -> str:
    """Refunds and exceptions are decided by a human of the community team."""
    inbox.create_ticket(member_id=member_id, subject="Concierge hand-over", body=request)
    return "A person from the community team will answer you by e-mail."


# Tools registered with the concierge model.
TOOLS = [member_bookings, cancellation_deadline, handover_to_community]
