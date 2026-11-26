
import pytest
from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["application"] == "ShopEase API"


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_readiness_endpoint(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_products_endpoint(client):
    response = client.get("/api/products")
    assert response.status_code == 200
    assert response.json["count"] == 3
    assert len(response.json["products"]) == 3
