from typing import Literal

from happy_api import BaseRequest, CookiesField, FileField, HeaderField, PathField, QueryField
from pydantic import Field


def test_purposes() -> None:
    class MyEndpoint(BaseRequest):
        item: str = Field(alias="item_alias")
        description: str = Field(validation_alias="description_alias")
        api_key: HeaderField[str] = "KEY"
        order_id: PathField[int] = Field(serialization_alias="order_id_alias")
        filter_: QueryField[Literal["all", "first"]] = Field(serialization_alias="filter")
        cook: CookiesField[str]
        file: FileField[bytes]

        _url = "https://example.com/{order_id_alias}"

    request = MyEndpoint(  # type: ignore
        item_alias="test",
        description_alias="test",
        order_id=1,
        filter_="all",
        cook="hello",
        file="123",
    )
    request_args = request.get_request_args()
    assert request_args["url"] == "https://example.com/1"
    assert request_args["params"] == {"filter": "all"}
    assert request_args["headers"] == {"api_key": "KEY"}
    assert request_args["json"] == {"item_alias": "test", "description": "test"}
    assert request_args["cookies"] == {"cook": "hello"}
    assert request_args["files"] == {"file": "123"}


def test_many_models() -> None:
    class MyEndpoint1(BaseRequest):
        item_1: str

    class MyEndpoint2(BaseRequest):
        item_2: str

    assert MyEndpoint1.get_field_names_grouped_by_purpose() != MyEndpoint2.get_field_names_grouped_by_purpose()
