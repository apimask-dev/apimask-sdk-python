"""Tests for the ApiMask client."""

import pytest

from apimask import ApiMask, AuthenticationError


def test_requires_api_key():
    with pytest.raises(AuthenticationError):
        ApiMask(api_key="")


def test_constructs_with_api_key():
    client = ApiMask(api_key="am_live_test")
    assert client.base_url == "https://api.apimask.dev"
    assert client.resume is not None
