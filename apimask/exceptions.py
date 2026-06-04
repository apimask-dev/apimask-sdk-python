"""Exception types raised by the ApiMask SDK."""

from __future__ import annotations


class ApiMaskError(Exception):
    """Base class for all ApiMask SDK errors."""


class AuthenticationError(ApiMaskError):
    """Raised when the API key is missing or invalid."""


class RateLimitError(ApiMaskError):
    """Raised when the account's rate limit is exceeded."""

    def __init__(self, message: str, retry_after: int | None = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class ApiResponseError(ApiMaskError):
    """Raised when the API returns an error envelope."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code
