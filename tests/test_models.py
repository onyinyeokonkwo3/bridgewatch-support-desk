from support_desk.api import customer_profile
from support_desk.invoices import Invoice
from support_desk.models.customer import Customer
from support_desk.models.ticket import Ticket


def test_a_customer_loads_from_a_database_row():
    from support_desk import db

    customer = Customer(**db.customer_row(1))
    assert customer.email == "ada@example.com" and customer.crm_id == "4421" and customer.phone is None


def test_a_customer_profile_loads_from_a_record():
    profile = customer_profile(2)
    assert profile["crm_id"] == "7" and profile["phone"] == "+1 617 555 0100"


def test_ticket_priority_is_validated_and_urgent_tickets_are_tagged():
    ticket = Ticket(subject="Site down", priority="urgent", customer_id=1)
    assert ticket.tags == ["urgent"] and ticket.assignee is None
    try:
        Ticket(subject="x", priority="whenever", customer_id=1)
    except ValueError:
        pass
    else:
        raise AssertionError("an unknown priority must be refused")


def test_invoices_serialize_themselves():
    assert Invoice("A-7", 1, 9.5).dict() == {"number": "A-7", "customer_id": 1, "total": 9.5}
