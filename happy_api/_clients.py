from collections.abc import Generator
from contextlib import contextmanager
from contextvars import ContextVar, Token
from typing import Any, ClassVar, cast

import httpx


class ContextMixin:
    CONTEXT_VAR_NAME: ClassVar[str] = ""
    DEFAULT_BASE_URL: ClassVar[str] = ""

    def __init__(
        self,
        base_url: str | None = None,
        **kwargs: Any,
    ) -> None:
        if base_url is None:
            base_url = self.get_default_base_url()

        kwargs["base_url"] = base_url
        super().__init__(**kwargs)

    def get_default_base_url(self) -> str:
        return self.DEFAULT_BASE_URL

    @classmethod
    def _get_context_var(cls) -> ContextVar[httpx.Client | httpx.AsyncClient]:
        context_var_name = cls.CONTEXT_VAR_NAME or cls.__name__
        if not hasattr(cls, "_context_var"):
            cls._context_var = ContextVar(context_var_name)  # type: ignore
        return cls._context_var  # type: ignore

    @contextmanager
    def set_default(self) -> Generator[None, None, None]:
        """Set client as a default one in context-local state."""
        token: Token = self._get_context_var().set(
            cast(httpx.Client | httpx.AsyncClient, self),
        )
        try:
            yield
        finally:
            self._get_context_var().reset(token)

    @classmethod
    def get_default(cls) -> httpx.Client | httpx.AsyncClient | None:
        return cls._get_context_var().get(None)


class SyncClient(ContextMixin, httpx.Client):
    pass


class AsyncClient(ContextMixin, httpx.AsyncClient):
    pass
