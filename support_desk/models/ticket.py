from typing import List, Optional

from pydantic import Field, root_validator

from support_desk.models.base import Model


class Ticket(Model):
    subject: str
    body: str = ""
    priority: str = Field("normal", regex=r"^(low|normal|high|urgent)$")
    customer_id: int
    assignee: Optional[str]
    queue: Optional[str]
    tags: List[str] = []

    @root_validator
    def urgent_tickets_are_tagged(cls, values):
        if values.get("priority") == "urgent" and "urgent" not in values.get("tags", []):
            values["tags"] = [*values.get("tags", []), "urgent"]
        return values


class TriageResult(Model):
    summary: str
    queue: str
    tokens: int
