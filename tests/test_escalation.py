from support_desk.api import escalate
from tests.conftest import FakeAnthropic

TICKET = {"customer_id": 1, "subject": "Dashboard down", "body": "Nothing loads since 9am. Cleared cache already."}


def test_an_escalated_ticket_gets_a_note_from_claude():
    result = escalate(TICKET)
    assert result == {"queue": "engineering", "note": "Ada Lovelace reports an outage. Escalating."}


def test_the_note_request_names_the_model_and_the_ticket():
    escalate(TICKET)
    request = FakeAnthropic.requests[-1]
    assert request["model"] == "claude-haiku-5-5" and request["max_tokens"] == 300
    assert "Dashboard down" in request["messages"][-1]["content"]
