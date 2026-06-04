"""ApiMask — official Python SDK."""

from apimask.client import ApiMask
from apimask.exceptions import (
    ApiMaskError,
    ApiResponseError,
    AuthenticationError,
    RateLimitError,
)

__version__ = "0.1.0"

__all__ = [
    "ApiMask",
    "ApiMaskError",
    "AuthenticationError",
    "RateLimitError",
    "ApiResponseError",
]
