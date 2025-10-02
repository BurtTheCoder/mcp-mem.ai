"""Pytest configuration and shared fixtures."""

import pytest


@pytest.fixture(autouse=True)
def reset_env(monkeypatch):
    """Reset environment variables for each test."""
    # This fixture runs automatically for all tests
    # You can add common env var cleanup here if needed
    pass
