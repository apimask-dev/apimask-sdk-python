"""Pydantic models for ApiMask requests and responses."""

from __future__ import annotations

from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiError(BaseModel):
    code: str
    message: str
    retry_after: Optional[int] = None


class Envelope(BaseModel, Generic[T]):
    """Standard response envelope returned by every endpoint."""

    success: bool
    data: Optional[T] = None
    error: Optional[ApiError] = None
    meta: dict[str, Any] = {}
