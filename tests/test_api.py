import httpx

from support_desk.api import create_ticket, reply_draft, search_help, status


def test_a_ticket_is_summarized_and_routed():
    result = create_ticket({"subject": "Charged twice", "body": "My invoice shows two charges.",
                            "customer_id": 1})
    assert result["ticket"]["queue"] == "finance" and result["summary"] == "Customer needs help."
    assert result["customer"]["emailAddress"] == "ada@example.com"


def test_when_the_model_is_busy_the_ticket_still_goes_to_support():
    result = create_ticket({"subject": "Help", "customer_id": 2}, model="limited")
    assert result["ticket"]["queue"] == "support" and result["summary"] == "(summary unavailable)"


def test_a_reply_is_drafted_from_the_stream():
    assert reply_draft({"subject": "Login fails", "customer_id": 1}) == "Thanks for reaching out! We're on it."


def test_help_center_search_returns_the_top_three():
    articles = ["Reset your password", "Update billing details", "Close an account", "Export data"]
    assert len(search_help("billing", articles)) == 3


def test_vendor_status():
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json={"status": {"indicator": "none"}}))
    assert status("https://status.example.test/api/v2/status.json", transport=transport)["operational"]
