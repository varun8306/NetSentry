import os
import tempfile
import pytest
from app import app
from database import init_db

@pytest.fixture()
def client(monkeypatch):
    import database
    fd, path = tempfile.mkstemp()
    os.close(fd)
    monkeypatch.setattr(database, "DB_PATH", path)
    database.init_db()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    os.unlink(path)

def test_health_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"

def test_summary_endpoint(client):
    response = client.get("/api/summary")
    assert response.status_code == 200
    assert response.get_json()["devices"] == 0
