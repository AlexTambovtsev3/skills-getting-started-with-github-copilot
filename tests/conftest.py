import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def activity_data(monkeypatch):
    data = {
        "Test Activity": {
            "description": "Test activity",
            "schedule": "Fridays",
            "max_participants": 3,
            "participants": ["student+test@example.com", "other@example.com"],
        }
    }
    monkeypatch.setattr(app_module, "activities", data)
    return data


@pytest.fixture
def client(activity_data):
    with TestClient(app_module.app) as test_client:
        yield test_client
