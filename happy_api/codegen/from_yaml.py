from collections.abc import Mapping
from pprint import pprint
from typing import Annotated, Any, NamedTuple

import datamodel_code_generator
import yaml
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, ValidationError
from pydantic.alias_generators import to_camel


def validate_response_dict(value: dict[str, Any]) -> dict:
    for key in value:
        if not isinstance(key, (str, int)):
            raise ValueError
        if not key.isdigit() and key != "default":
            raise ValueError
    return value


ResponseDict = Annotated[
    dict,
    BeforeValidator(validate_response_dict),
]


class Endpoint(BaseModel):
    description: str = ""
    operation_id: str = ""
    request_body: dict = {}
    responses: ResponseDict = {}
    summary: str = ""
    tags: list[str] = []
    parameters: list = []
    x_code_samples: list | None = Field([], alias="x-codeSamples")
    security: list = []
    callbacks: dict = {}

    model_config = ConfigDict(
        extra="forbid",
        alias_generator=to_camel,
    )


class Path(BaseModel):
    get: Endpoint | None = None
    post: Endpoint | None = None
    put: Endpoint | None = None
    patch: Endpoint | None = None
    delete: Endpoint | None = None


ins = {'query', 'path'}
attr_types = {
    "string": "str",
    "int32": "int",
    "integer": "int",
    "number": "float",
    "boolean": "bool",
    "array": "list",
    "object": None,
}
purposes = {
    "query": "QueryField",
    "path": "PathField",
}


class ModelAttribute(NamedTuple):
    name: str
    purpose: str
    type_: str
    default: str | None
    description: str | None
    field_args: Mapping = {}
    config_dict: Mapping = {}

    def render(self) -> str:
        type_ = self._render_type()

        attr = f"    {self.name}: {type_}"
        if self.default is not None:
            attr += f" = \"{self.default}\""
        if self.description is not None:
            attr += f"\n    \"\"\"{self.description}\"\"\""
        return attr

    def _render_type(self) -> str:
        if self.purpose:
            return f"{self.purpose}[{self.type_}]"
        return self.type_

    def _render_default(self) -> str:
        if self.default is None:
            return f" = {self.default}"
        return ""


with open("document.yaml", "r") as file:
    data = yaml.safe_load(file)
    for url, path in data["paths"].items():
        p = Path.model_validate(path)
        for method in path.keys():
            endpoint: Endpoint = getattr(p, method)
            class_name = endpoint.operation_id[0].upper() + endpoint.operation_id[1:]
            print(f"class {class_name}(BaseRequest):")
            attrs: list[ModelAttribute] = []
            if method.lower() == "post":
                try:
                    properties = endpoint.request_body["content"]["application/json"]["schema"]["properties"]
                except KeyError:
                    pass
                else:
                    for name, prop in properties.items():
                        ref = prop.get("$ref")
                        if ref is not None:
                            type_ = ref.split("/")[-1]
                        else:
                            type_ = attr_types[prop.get("type")]

                        attrs.append(
                            ModelAttribute(
                                name=name,
                                purpose="",
                                type_=type_,
                                default=prop.get("default"),
                                description=prop.get("description"),
                            )
                        )
            for param in endpoint.parameters:
                attrs.append(
                    ModelAttribute(
                        name=param["name"],
                        purpose=purposes[param["in"]],
                        type_=attr_types[param["schema"]["type"]],
                        default=param["schema"].get("default"),
                        description=param["schema"].get("description"),
                    )
                )
            for attr in attrs:
                print(attr.render())
            print(f'\n    _url = "{url}"')
            print(f'    _method = "{method.upper()}"')
            print("\n")


class FromYamlParser:
    def __init__(self, yaml_schema: str | dict) -> None:
        if isinstance(yaml_schema, str):
            yaml_schema = yaml.safe_load(yaml_schema)

        self.yaml_schema: dict = yaml_schema
        self.api_types = []
        self.endpoints = []
        self.responses = []
