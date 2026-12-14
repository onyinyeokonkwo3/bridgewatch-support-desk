from typing import Optional

from pydantic import Field, field_validator

from support_desk.models.base import Model


class Customer(Model):
    id: int
    name: str
    email: str = Field(alias="emailAddress")
    # The CRM's account id. The database stores it as a number.
    crm_id: str
    plan: str = "starter"
    phone: Optional[str] = None

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):
        return value.lower()
