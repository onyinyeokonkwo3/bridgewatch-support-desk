"""Claude: writes the hand-off note engineers read when a ticket is escalated."""

import anthropic
import httpx

from support_desk.config import ANTHROPIC_API_KEY, ANTHROPIC_BASE_URL, HTTP_CLIENT_OPTIONS, NOTE_MODEL

SYSTEM = (
    "You turn customer support tickets into hand-off notes for on-call engineers. "
    "Be brief: what is broken, who is affected, what the customer already tried."
)


def make_client():
    # Same timeout and User-Agent as every other outbound call (see config.HTTP_CLIENT_OPTIONS).
    http = httpx.Client(timeout=HTTP_CLIENT_OPTIONS["timeout"], headers=HTTP_CLIENT_OPTIONS["headers"])
    return anthropic.Anthropic(api_key=ANTHROPIC_API_KEY or "unset", base_url=ANTHROPIC_BASE_URL, http_client=http)


def escalation_note(ticket, customer_name, client=None):
    """A short note for engineering about ``ticket``, written by Claude."""
    client = client or make_client()
    message = client.messages.create(
        model=NOTE_MODEL,
        max_tokens=300,
        temperature=0.2,  # notes should read the same way every time
        system=SYSTEM,
        messages=[{"role": "user", "content": f"Customer: {customer_name}\nSubject: {ticket.subject}\n\n{ticket.body}"}],
    )
    return "".join(block.text for block in message.content if block.type == "text")
