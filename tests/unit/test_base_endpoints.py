# tests/unit/test_base_endpoints.py
import pytest
from fastapi.testclient import TestClient

from app.main import app


# Фикстура создает клиент. Без 'with' lifespan не запускается!
@pytest.fixture
def client():
    return TestClient(app)


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["message"] == "Smart Agent API"
    assert data["version"] == "0.1.0"
    assert data["environment"] == "test"  # Проверяем, что conftest сработал


def test_info_endpoint_does_not_leak_passwords(client):
    response = client.get("/info")
    assert response.status_code == 200

    data = response.json()
    assert data["service"] == "Smart Agent"
    assert data["environment"] == "test"

    # Проверяем, что мы случайно не выводим пароли в /info
    assert "password" not in str(data["database"]).lower()
