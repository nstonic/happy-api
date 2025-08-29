from typing import Annotated

from pydantic import Field, PlainSerializer

from ._annotations import HeaderField


def serialize_bearer_token(value: str) -> str:
    if value.startswith("Bearer "):
        return value
    return f"Bearer {value}"


BearerToken = Annotated[
    HeaderField[str],
    PlainSerializer(
        serialize_bearer_token,
        return_type=str,
    ),
    Field(serialization_alias="Authorization"),
]
