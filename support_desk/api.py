"""Request handlers (framework-agnostic: they take and return plain data)."""

from support_desk import db
from support_desk.integrations.claude_notes import escalation_note
from support_desk.integrations.status_page import vendor_status
from support_desk.models.customer import Customer
from support_desk.models.ticket import Ticket
from support_desk.services.billing import billing_summary
from support_desk.services.replies import draft_reply
from support_desk.services.search import rank_articles
from support_desk.services.triage import triage


def create_ticket(payload, model=None):
    ticket = Ticket.parse_obj(payload)
    result = triage(ticket, model=model)
    ticket = ticket.copy(update={"queue": result.queue})
    customer = Customer.parse_obj(db.customer_row(ticket.customer_id))
    return {"ticket": ticket.dict(exclude_none=True), "summary": result.summary,
            "customer": customer.dict(by_alias=True, exclude_none=True)}


def customer_profile(customer_id):
    return Customer.from_orm(db.customer_record(customer_id)).dict()


def reply_draft(payload):
    return "".join(draft_reply(Ticket.parse_obj(payload)))


def search_help(question, articles):
    return rank_articles(question, articles)[:3]


def status(url, **client_options):
    return vendor_status(url, **client_options)


def billing(customer_id):
    return billing_summary(customer_id)


def escalate(payload):
    """Send a ticket to engineering with a hand-off note."""
    ticket = Ticket.parse_obj(payload)
    name = db.customer_row(ticket.customer_id)["name"]
    return {"queue": "engineering", "note": escalation_note(ticket, name)}
