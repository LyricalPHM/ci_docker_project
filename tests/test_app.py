import pytest

from app import app


@pytest.fixture
def client():
    with app.test_client() as client:
        yield client


def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_response_text(client):
    response = client.get("/")
    assert response.data == b"Hello, Docker CI with Kubernetes!"


def test_health_status_code(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_response_text(client):
    response = client.get("/health")
    assert response.data == b"OK"
