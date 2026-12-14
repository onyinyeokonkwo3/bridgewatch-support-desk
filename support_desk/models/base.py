from pydantic import BaseModel, ConfigDict


class Model(BaseModel):
    """Settings shared by every model."""

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        populate_by_name=True,
        coerce_numbers_to_str=True,
    )
