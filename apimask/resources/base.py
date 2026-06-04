"""Base resource class."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from apimask.client import ApiMask


class Resource:
    def __init__(self, client: "ApiMask") -> None:
        self._client = client
