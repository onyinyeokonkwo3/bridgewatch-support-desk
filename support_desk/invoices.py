"""Invoice exports. A plain dataclass: its .dict() and .json() are our own, not pydantic's."""

import json
from dataclasses import asdict, dataclass


@dataclass
class Invoice:
    number: str
    customer_id: int
    total: float

    def dict(self):
        return asdict(self)

    def json(self):
        return json.dumps(self.dict())
