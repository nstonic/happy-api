from abc import ABC
from typing import Annotated, Any, AnyStr, Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class OpenApiNode(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        use_attribute_docstrings=True,
        validate_default=True,
        validate_assignment=True,
        extra="allow",
    )


class Info(OpenApiNode):
    """Provides metadata about the API. The metadata can be used by the clients if needed."""
    title: str
    """The title of the application."""
    description: str | None = None
    """A short description of the application."""
    terms_of_service: str | None = None
    """A URL to the Terms of Service for the API. MUST be in the format of a URL."""
    contact: str | None = None
    """Contact information for the exposed API."""
    licence: str | None = None
    """License information for the exposed API."""
    version: str
    """The version of the API definition 
    (which is distinct from the OpenAPI specification version or the API implementation version)."""
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`


class Variable(OpenApiNode):
    """An object representing a Server Variable for server URL template substitution."""
    enum: list | None = None
    """An enumeration of primitive type values to be used if the substitution options are from a limited set."""
    default: Any  # TODO Возможно тут не Any
    """Required. The default value to use for substitution if an alternate value is not specified, 
    and will be sent if an alternative value is not supplied. Unlike the Schema Object's default, 
    this value MUST be provided by the consumer."""
    description: str | None = None
    """An optional description for the server variable."""
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`


class Server(OpenApiNode):
    """An object representing a Server."""
    url: str
    """A URL to the target host. This URL supports Server Variables and may be relative, 
    to indicate that the host location is relative to the location where the OpenAPI definition is being served. 
    Variable substitutions will be made when a variable is named in {brackets}."""
    description: str | None = None
    """An optional string describing the host designated by the URL."""
    variables: dict[str, Variable] | None = None
    """A map between a variable name and its value. The value is used for substitution in the server's URL template."""
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`


class ExternalDocs:
    description: str | None = None
    """A short description of the target documentation."""
    url: str
    """The URL for the target documentation. Value MUST be in the format of a URL."""


class JsonSchemaBase(OpenApiNode):
    title: str | None
    """Can be used to decorate a user interface with information about the data produced by this user interface"""
    description: str | None = None
    """Can be used to decorate a user interface with information about the data produced by this user interface"""
    enum: list[Any] | None
    """The value of this keyword MUST be an array. This array SHOULD have at least one element. 
    Elements in the array SHOULD be unique."""
    default: Any = None
    format: Literal['int32', 'int64', 'float', 'double', 'byte', 'binary', 'date', 'date-time', 'password', None] = None
    """While relying on JSON Schema's defined formats, the OAS offers a few additional predefined formats."""
    # TODO Разобраться с allOf, oneOf, anyOf и not


class BooleanSchema(JsonSchemaBase):
    type: Literal['boolean']


class ArraySchema(JsonSchemaBase):
    type: Literal['array']
    items: SchemaObject | Ref
    """Value MUST be an object and not an array. Inline or referenced schema MUST be of a Schema Object 
    and not a standard JSON Schema. items MUST be present if the type is array."""
    max_items: int | None = None
    """Maximum count of items in array."""
    min_items: int | None = None
    """Minimum count of items in array."""
    unique_items: bool | None = None
    """Allow only unique items in array."""


class StringSchema(JsonSchemaBase):
    type: Literal['string']
    pattern: str | None = None
    """This string SHOULD be a valid regular expression, according to the ECMA 262 regular expression dialect.
    See http://json-schema.org/latest/json-schema-validation.html#rfc.section.6.3.3. 
    See also Regex 101 to debug regex."""
    max_length: int | None = None
    """Maximum string's length."""
    min_length: int | None = None
    """Minimum string's length."""


class NumberSchema(JsonSchemaBase):
    type: Literal['number', 'integer']
    maximum: int | float | None = None
    """Maximum value."""
    exclusive_maximum: int | float | None = None
    """Indicate if the value must be < maximum."""
    minimum: int | float | None = None
    """Minimum value."""
    exclusive_minimum: int | float | None = None
    """Indicate if the value must be > maximum."""
    multiple_of: int | float | None = None
    """The value must be a multiple of."""


class ObjectSchema(JsonSchemaBase):
    type: Literal['object']
    required: list[str] = []
    """The value of this keyword MUST be an array. Elements of this array, if any, MUST be strings, and MUST be unique.
    An object instance is valid against this keyword if every item in the array 
    is the name of a property in the instance. Omitting this keyword has the same behavior as an empty array.
    See http://json-schema.org/latest/json-schema-validation.html#rfc.section.6.5.3"""
    max_properties: int | None = None
    """An object instance is valid against "maxProperties" if its number of properties is less than, 
    or equal to, the value of this keyword."""
    min_properties: int | None = None
    """An object instance is valid against "minProperties" if its number of properties is greater than, 
    or equal to, the value of this keyword."""
    properties: list[SchemaObject] = []
    """Property definitions MUST be a Schema Object and not a standard JSON Schema (inline or referenced)."""
    additional_properties: bool | SchemaObject | None = None

JsonSchema = Annotated[
    BooleanSchema | ArraySchema | StringSchema | NumberSchema | ObjectSchema,
    Field(discriminator="type")
]


class Example(OpenApiNode):
    summary: str | None
    """Short description for the example."""
    description: str | None = None
    """Long description for the example."""
    value: Any = None
    """Embedded literal example. The value field and externalValue field are mutually exclusive. 
    To represent examples of media types that cannot naturally represented in JSON or YAML, 
    use a string value to contain the example, escaping where necessary."""
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`
    #  TODO Может быть $ref


class Parameter(OpenApiNode):
    name: str
    """The name of the parameter. Parameter names are case sensitive."""
    in_: Literal['query', 'header', 'path', 'cookie'] = Field(alias="in")
    """The location of the parameter."""
    description: str | None = None
    """A brief description of the parameter. This could contain examples of use."""
    required: bool = False
    """Determines whether this parameter is mandatory. If the parameter location is "path", 
    this property is REQUIRED and its value MUST be true. Otherwise, the property MAY be included 
    and its default value is false."""
    deprecated: bool = False
    """Specifies that a parameter is deprecated and SHOULD be transitioned out of usage."""
    allow_empty_value: bool = False
    """Sets the ability to pass empty-valued parameters. This is valid only for query parameters 
    and allows sending a parameter with an empty value. Default value is false. 
    If style is used, and if behavior is n/a (cannot be serialized), the value of allowEmptyValue SHALL be ignored."""
    schema: JsonSchema | OpenApiSchema | None = None
    style: Literal['form', 'simple', None] = None
    explode: bool = Field(
        default_factory=lambda d: True if d.get("style") == "form" else False,
    )
    """When this is true, parameter values of type array or object generate separate parameters for each value 
    of the array or key-value pair of the map. For other types of parameters this property has no effect. 
    When style is form, the default value is true. For all other styles, the default value is false."""
    allow_reversed: bool = False
    """Determines whether the parameter value SHOULD allow reserved characters, 
    as defined by RFC3986 ```:/?#[]@!$&'()*+,;=``` 
    to be included without percent-encoding. 
    This property only applies to parameters with an in value of query. The default value is false."""
    example: Any = None
    """Example of the media type. The example SHOULD match the specified schema and encoding properties if present. 
    The example field is mutually exclusive of the examples field. 
    Furthermore, if referencing a schema which contains an example, 
    the example value SHALL override the example provided by the schema. 
    To represent examples of media types that cannot naturally be represented in JSON or YAML, 
    a string value can contain the example with escaping where necessary."""
    examples: dict[str, Example] | None = None
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`
    #  TODO Может быть $ref

class Get(OpenApiNode):
    tags: list[str]
    """A list of tags for API documentation control. 
    Tags can be used for logical grouping of operations by resources or any other qualifier."""
    summary: str | None = Field(None, max_length=120)
    """A short summary of what the operation does. For maximum readability in editing or documentation generation tools,
    this field SHOULD be less than 120 characters."""
    description: str | None = None
    """A verbose explanation of the operation behavior. CommonMark syntax can be used for rich text representation."""
    external_docs: ExternalDocs | None = None
    """Additional external documentation for this operation."""
    operation_id: str | None = None
    """Unique string used to identify the operation. 
    The id MUST be unique among all operations described in the API. 
    Tools and libraries MAY use the operationId to uniquely identify an operation, therefore, 
    it is recommended to follow common programming naming conventions."""
    parameters: list[Parameter]
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`


class Path(OpenApiNode):
    """Holds the relative paths to the individual endpoints and their operations.
    The path is appended to the URL from the Server Object in order to construct the full URL.
    The Paths MAY be empty, due to ACL constraints."""
    summary: str
    """An optional, string summary, intended to apply to all operations in this path."""
    description: str | None = None
    """An optional, string description, intended to apply to all operations in this path."""
    servers: list[Server] = []
    """An alternative server array to service all operations in this path."""
    get: Get | None = None
    """A definition of a GET operation on this path."""
    put: Put | None = None
    post: Post | None = None
    delete: Delete | None = None
    options: Options | None = None
    head: Head | None = None
    patch: Patch | None = None
    #  TODO Могут присутствовать дополнительные поля, начинающиеся на `x-`


class OpenApi(OpenApiNode):
    openapi: str
    """This string MUST be the semantic version number of the OpenAPI Specification version 
    that the OpenAPI document uses. The openapi field SHOULD be used by tooling specifications 
    and clients to interpret the OpenAPI document. This is not related to the API info.version string."""
    info: Info
    """Provides metadata about the API. The metadata can be used by the clients if needed."""
    servers: list[Server] = []
    """An array of Server Objects, which provide connectivity information to a target server. 
    If the servers property is not provided, or is an empty array, 
    the default value would be a Server Object with a url value of /."""
    paths: dict[str, Path] = []
    """The available paths and operations for the API."""
