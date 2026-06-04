"""ApiMask base client (sync + async).

Phase 0 scaffold — transport and resource methods are stubbed.
"""

from __future__ import annotations

from apimask.exceptions import AuthenticationError
from apimask.resources import AppStore, Content, Dev, Ocr, Pdf, Resume

DEFAULT_BASE_URL = "https://api.apimask.dev"


class ApiMask:
    def __init__(self, api_key: str, base_url: str = DEFAULT_BASE_URL) -> None:
        if not api_key:
            raise AuthenticationError("`api_key` is required")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

        self.resume = Resume(self)
        self.appstore = AppStore(self)
        self.pdf = Pdf(self)
        self.ocr = Ocr(self)
        self.dev = Dev(self)
        self.content = Content(self)

    def request(self, path: str, json: dict | None = None) -> dict:
        """Low-level sync request. Not implemented yet."""
        raise NotImplementedError

    async def request_async(self, path: str, json: dict | None = None) -> dict:
        """Low-level async request. Not implemented yet."""
        raise NotImplementedError
