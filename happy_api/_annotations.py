from typing import (
    TYPE_CHECKING,
    Annotated,
    Any,
    Literal,
    TypeVar,
)

T = TypeVar('T')
Purpose = Literal[
    "header",
    "query",
    "path",
    "json",
    "cookie",
    "file",
]


class Field:
    purpose: Purpose
    __slots__ = ("purpose",)


class _HeaderField(Field):
    purpose: Purpose = "header"


class _QueryField(Field):
    purpose: Purpose = "query"


class _PathField(Field):
    purpose: Purpose = "path"


class _JsonField(Field):
    purpose: Purpose = "json"


class _CookiesField(Field):
    purpose: Purpose = "cookie"


class _FileField(Field):
    purpose: Purpose = "file"


class BaseAnnotation:
    def __init__(self, base_type: type[Field]) -> None:
        self._base_type = base_type

    def __getitem__(self, args: Any) -> Any:
        if isinstance(args, tuple):
            type_ = args[0]
        else:
            type_ = args
        return Annotated[type_, self._base_type()]


if TYPE_CHECKING:
    QueryField = Annotated[T, _QueryField()]
    HeaderField = Annotated[T, _HeaderField()]
    PathField = Annotated[T, _PathField()]
    JsonField = Annotated[T, _JsonField()]
    CookiesField = Annotated[T, _CookiesField()]
    FileField = Annotated[T, _FileField()]
else:
    QueryField = BaseAnnotation(_QueryField)
    HeaderField = BaseAnnotation(_HeaderField)
    PathField = BaseAnnotation(_PathField)
    JsonField = BaseAnnotation(_JsonField)
    CookiesField = BaseAnnotation(_CookiesField)
    FileField = BaseAnnotation(_FileField)
