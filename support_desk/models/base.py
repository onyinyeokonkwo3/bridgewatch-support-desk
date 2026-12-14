from pydantic import BaseModel


class Model(BaseModel):
    """Settings shared by every model."""

    class Config:
        orm_mode = True
        anystr_strip_whitespace = True
        allow_population_by_field_name = True
