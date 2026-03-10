import pytest
from unittest.mock import patch
from app.main import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "GitHub Gist Proxy API"


@patch("app.main.requests.get")
def test_list_public_gists_success(mock_get, client):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {"id": "123", "description": "Test gist"}
    ]

    response = client.get("/gists/public")

    assert response.status_code == 200
    data = response.get_json()
    assert data[0]["id"] == "123"