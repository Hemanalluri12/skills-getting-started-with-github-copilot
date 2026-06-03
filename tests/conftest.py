"""
Pytest configuration and shared fixtures for the test suite
"""
import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.fixture
def client():
    """
    Provides a TestClient instance with a fresh app for each test.
    This ensures test isolation by creating a new app instance per test.
    """
    return TestClient(app)
