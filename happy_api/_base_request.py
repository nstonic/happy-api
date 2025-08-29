from collections import defaultdict
from types import MethodType
from typing import Any, ClassVar, Literal, TypeAlias, cast

import httpx
from pydantic import BaseModel, ConfigDict
from pydantic.fields import FieldInfo

from ._annotations import Field, Purpose
from ._clients import AsyncClient, SyncClient
from .exceptions import ApiToolsError

FieldName = str
FieldNamesGroupedByPurpose = dict[Purpose, set[FieldName]]
DumpedFields = dict[FieldName, Any]
Method = Literal[
    "GET",
    "POST",
    "PUT",
    "PATCH",
    "DELETE",
    "OPTIONS",
    "HEAD",
]
RequestParam = Purpose | Literal["url"]
UseClientDefault: TypeAlias = httpx._client.UseClientDefault


class ParsableResponse(httpx.Response):
    def parse_response(self) -> BaseModel:  # type: ignore
        pass


class BaseRequest(BaseModel):
    _url: ClassVar[str]
    _method: ClassVar[Method]
    _response_model: ClassVar[type[BaseModel] | None] = None
    _sync_client_class: ClassVar[type[SyncClient]] = SyncClient
    _async_client_class: ClassVar[type[AsyncClient]] = AsyncClient

    __field_names_grouped_by_purpose: ClassVar[FieldNamesGroupedByPurpose | None] = None

    model_config = ConfigDict(
        extra='forbid',
        frozen=True,
    )

    @classmethod
    def _group_field_names_by_purpose(cls) -> None:
        field_names_grouped_by_purpose = defaultdict(set)

        for field_name, field_info in cls.model_fields.items():
            purpose = cls._get_field_purpose(field_info)
            field_names_grouped_by_purpose[purpose].add(
                cls._get_field_alias_name(field_info) or field_name,
            )

        cls.__field_names_grouped_by_purpose = dict(field_names_grouped_by_purpose.items())

    @classmethod
    def get_field_names_grouped_by_purpose(cls) -> FieldNamesGroupedByPurpose:
        if cls.__field_names_grouped_by_purpose is None:
            cls._group_field_names_by_purpose()
        return cast(FieldNamesGroupedByPurpose, cls.__field_names_grouped_by_purpose)

    def _filter_dump_by_purpose(
            self,
            dumped_fields: DumpedFields,
            purpose: Purpose,
    ) -> DumpedFields:
        field_names_grouped_by_purpose = self.get_field_names_grouped_by_purpose()
        wanted_field_names = field_names_grouped_by_purpose.get(purpose, set())

        filtered_dump = {}
        for name, value in dumped_fields.items():
            if name in wanted_field_names:
                filtered_dump[name] = value
        return filtered_dump

    def get_url(self, dumped_fields: dict) -> str:
        path_params = self._filter_dump_by_purpose(dumped_fields, "path")
        return self._url.format(**path_params)

    def get_params(self, dumped_fields: dict[str, Any]) -> DumpedFields | None:
        return self._filter_dump_by_purpose(dumped_fields, "query") or None

    def get_headers(self, dumped_fields: dict[str, Any]) -> DumpedFields | None:
        return self._filter_dump_by_purpose(dumped_fields, "header") or None

    def get_json(self, dumped_fields: dict[str, Any]) -> DumpedFields | None:
        return self._filter_dump_by_purpose(dumped_fields, "json") or None

    def get_cookies(self, dumped_fields: dict[str, Any]) -> DumpedFields | None:
        return self._filter_dump_by_purpose(dumped_fields, "cookie") or None

    def get_files(self, dumped_fields: dict[str, Any]) -> DumpedFields | None:
        return self._filter_dump_by_purpose(dumped_fields, "file") or None

    def dump_fields(self) -> dict:
        return self.model_dump(
            by_alias=True,
            exclude_none=True,
            mode="json",
        )

    def get_request_args(self) -> dict:
        dumped_fields = self.dump_fields()
        return {
            "url": self.get_url(dumped_fields),
            "params": self.get_params(dumped_fields),
            "headers": self.get_headers(dumped_fields),
            "json": self.get_json(dumped_fields),
            "cookies": self.get_cookies(dumped_fields),
            "files": self.get_files(dumped_fields),
        }

    def add_parse_response_method(self, response: httpx.Response) -> ParsableResponse:
        response_model = self._response_model

        def parse_response(r: ParsableResponse) -> BaseModel:
            if response_model is None:
                raise ApiToolsError(f"Response model is not set for request model {self.__class__.__name__}")
            return response_model.model_validate_json(r.text)

        response.parse_response = MethodType(parse_response, response)
        return response  # type: ignore

    def send(
            self,
            *,
            follow_redirects: bool | UseClientDefault = httpx.USE_CLIENT_DEFAULT,
            timeout: int | float | UseClientDefault = httpx.USE_CLIENT_DEFAULT,
            session: httpx.Client | httpx.AsyncClient | None = None,
    ) -> ParsableResponse:
        session = cast(
            httpx.Client,
            session or self._sync_client_class.get_default() or self._sync_client_class(),
        )
        response = session.request(
            self._method,
            timeout=timeout,
            follow_redirects=follow_redirects,
            **self.get_request_args(),
        )
        self.check_response(response)
        parsable_response = self.add_parse_response_method(response)
        return parsable_response

    async def asend(
            self,
            *,
            follow_redirects: bool | UseClientDefault = httpx.USE_CLIENT_DEFAULT,
            timeout: int | float | UseClientDefault = httpx.USE_CLIENT_DEFAULT,
            session: httpx.Client | httpx.AsyncClient | None = None,
    ) -> ParsableResponse:
        session = cast(
            httpx.AsyncClient,
            session or self._async_client_class.get_default() or self._async_client_class(),
        )
        response = await session.request(
            self._method,
            timeout=timeout,
            follow_redirects=follow_redirects,
            **self.get_request_args(),
        )
        self.check_response(response)
        parsable_response = self.add_parse_response_method(response)
        return parsable_response

    def check_response(self, response: httpx.Response) -> None:
        pass

    @staticmethod
    def _get_field_purpose(field_info: FieldInfo) -> Purpose:
        for item in field_info.metadata:
            if isinstance(item, Field):
                return item.purpose  # type: ignore
        return "json"

    @staticmethod
    def _get_field_alias_name(field_info: FieldInfo) -> str | None:
        #  TODO Возможно есть специфика с alias_priority. Нужно проверить и учесть.
        if field_info.alias:
            return field_info.alias
        if field_info.serialization_alias:
            return field_info.serialization_alias
        return None
