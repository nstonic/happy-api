from contextvars import ContextVar

from happy_api import ContextMixin
from httpx import Client


def test_context_var() -> None:
    class MyClient(ContextMixin, Client):
        pass

    assert not hasattr(MyClient, "_context_var")
    context_var = MyClient._get_context_var()
    assert type(context_var) is ContextVar
    assert context_var.name == "MyClient"
    assert hasattr(MyClient, "_context_var")
    assert MyClient._context_var == context_var

    class AnotherClient(ContextMixin, Client):
        pass

    assert AnotherClient._get_context_var() != context_var


def test_custom_context_var_name() -> None:
    class MyClient(ContextMixin, Client):
        CONTEXT_VAR_NAME = "test"

    context_var = MyClient._get_context_var()
    assert context_var.name == "test"


def test_default() -> None:
    class MyClient(ContextMixin, Client):
        pass

    with MyClient().set_default():
        assert isinstance(MyClient.get_default(), MyClient)
    assert MyClient.get_default() is None
