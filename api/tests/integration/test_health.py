from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

class TestHealth:

    def test_if_api_is_healthy(self) -> None:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    def test_if_database_is_healthy(self) -> None:
        response = client.get("/health/db")

        assert response.status_code == 200
        assert response.json() == {"status": "ok", "postgis": "3.7 USE_GEOS=1 USE_PROJ=1 USE_STATS=1"}

