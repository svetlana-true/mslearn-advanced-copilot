from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_spain_cities():
    """Test getting list of cities in Spain."""
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert "Seville" in response.json()  # Using the actual city in Spain from the data
    assert isinstance(response.json(), list)


def test_spain_monthly_data():
    """Test getting monthly weather data for Seville."""
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "high" in data  # Weather data has high/low temps
    assert "low" in data


def test_spain_invalid_city():
    """Test response for invalid Spanish city."""
    response = client.get("/countries/Spain/InvalidCity/January")
    assert response.status_code == 404
    assert response.json()["detail"] == "City not found"