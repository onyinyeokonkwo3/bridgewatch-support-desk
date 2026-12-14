import httpx

from support_desk.config import HTTP_CLIENT_OPTIONS


def make_client(**overrides):
    """An outbound HTTP client with the shared settings; tests pass transport=..."""
    return httpx.Client(**{**HTTP_CLIENT_OPTIONS, **overrides})
