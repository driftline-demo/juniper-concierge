"""Tests of the concierge tools."""
import datetime as dt

from concierge.tools import TOOLS, cancellation_deadline, handover_to_community


class Inbox:
    def __init__(self):
        self.tickets = []

    def create_ticket(self, **kw):
        self.tickets.append(kw)


def test_deadline_is_24_hours_before_start():
    assert cancellation_deadline({"start": "2030-01-12T09:00:00"}) == dt.datetime(2030, 1, 11, 9, 0)


def test_refund_requests_go_to_the_community_team():
    inbox = Inbox()
    answer = handover_to_community("m1", "Please refund my booking", inbox)
    assert inbox.tickets[0]["member_id"] == "m1"
    assert "community team" in answer


def test_handover_is_registered():
    assert handover_to_community in TOOLS
