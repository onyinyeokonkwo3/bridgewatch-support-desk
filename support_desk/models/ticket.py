from typing import List, Optional

from pydantic import Field, model_validator

from support_desk.models.base import Model


class Ticket(Model):
    subject: str
    body: str = ""
    priority: str = Field("normal", pattern=r"^(low|normal|high|urgent)$")
    customer_id: int
    assignee: Optional[str] = None
    queue: Optional[str] = None
    tags: List[str] = []

    @model_validator(mode="after")
    def urgent_tickets_are_tagged(self) -> "Ticket":
        if self.priority == "urgent" and "urgent" not in self.tags:
            self.tags = [*self.tags, "urgent"]
        return self


class TriageResult(Model):
    summary: str
    queue: str
    tokens: int
