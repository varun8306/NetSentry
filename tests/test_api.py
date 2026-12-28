import os
import tempfile
import pytest
from app import app
import database

@pytest.fixture()
def client(monkeypatch):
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

def test_network_endpoints(client):
    assert client.get("/api/network/interfaces").status_code == 200
    assert client.get("/api/network/local").status_code == 200
    assert client.get("/api/network/status").status_code == 200

def test_passive_discovery_endpoint(client, monkeypatch):
    import app as app_module
    monkeypatch.setattr(app_module, "discovery_snapshot", lambda: {
        "network": {"local_ip": "192.168.1.10"},
        "interfaces": [], "devices": [{
            "ip_address": "192.168.1.20",
            "mac_address": "aa:bb:cc:dd:ee:ff",
            "hostname": None, "neighbor_state": "stale"
        }],
        "captured_at": "2026-01-01T00:00:00+00:00",
        "method": "passive_neighbor_table"
    })
    response = client.post("/api/network/discover")
    assert response.status_code == 200
    assert response.get_json()["devices_observed"] == 1
    rows = client.get("/api/devices").get_json()
    assert rows[0]["ip_address"] == "192.168.1.20"
    assert rows[0]["status"] == "active"

def test_device_not_found(client):
    assert client.get("/api/devices/999").status_code == 404
