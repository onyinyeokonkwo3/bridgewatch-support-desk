"""Summarize a new ticket and route it to a queue."""

from support_desk.config import QUEUES
from support_desk.llm.client import chat
from support_desk.llm.errors import with_fallback
from support_desk.models.ticket import Ticket, TriageResult

PROMPT = (
    "Summarize this support ticket in one sentence, then on a new line give one label: "
    "billing, outage or general."
)


def _unavailable():
    return TriageResult(summary="(summary unavailable)", queue=QUEUES["general"], tokens=0)


@with_fallback(_unavailable)
def triage(ticket: Ticket, model=None) -> TriageResult:
    options = {"model": model} if model else {}
    resp = chat([{"role": "system", "content": PROMPT},
                 {"role": "user", "content": f"{ticket.subject}\n\n{ticket.body}"}], **options)
    text = resp["choices"][0]["message"]["content"]
    summary, _, label = text.partition("\n")
    return TriageResult(summary=summary.strip(), queue=QUEUES.get(label.strip().lower(), QUEUES["general"]),
                        tokens=resp["usage"]["total_tokens"])
