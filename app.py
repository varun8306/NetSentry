from flask import Flask, jsonify
from database import init_db, get_connection
from discovery import get_interfaces, get_network_details, get_neighbors, discovery_snapshot
from datetime import datetime, timezone

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

@app.get("/")
def dashboard():
    from flask import render_template
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "NetSentry API", "version": "0.2.0"})

@app.get("/api/summary")
def summary():
    with get_connection() as conn:
        devices = conn.execute("SELECT COUNT(*) FROM devices").fetchone()[0]
        active = conn.execute("SELECT COUNT(*) FROM devices WHERE status = 'active'").fetchone()[0]
        alerts = conn.execute("SELECT COUNT(*) FROM alerts WHERE status = 'open'").fetchone()[0]
        events = conn.execute("SELECT COUNT(*) FROM traffic_events").fetchone()[0]
    return jsonify({"devices": devices, "active_devices": active,
                    "inactive_devices": max(devices-active, 0),
                    "open_alerts": alerts, "traffic_events": events,
                    "monitoring": "passive discovery"})

@app.get("/api/network/interfaces")
def network_interfaces():
    return jsonify(get_interfaces())

@app.get("/api/network/local")
def network_local():
    return jsonify(get_network_details())

@app.get("/api/network/status")
def network_status():
    with get_connection() as conn:
        count = conn.execute("SELECT COUNT(*) FROM devices").fetchone()[0]
        latest = conn.execute("SELECT MAX(last_seen) FROM devices").fetchone()[0]
    return jsonify({"mode": "passive_neighbor_table", "known_devices": count,
                    "last_discovery": latest,
                    "note": "Only devices visible in the operating system neighbor table are reported."})

@app.post("/api/network/discover")
def discover():
    # This endpoint only reads the local OS neighbor cache. No subnet probing.
    snapshot = discovery_snapshot()
    now = datetime.now(timezone.utc).isoformat()
    with get_connection() as conn:
        for device in snapshot["devices"]:
            conn.execute("""
                INSERT INTO devices (ip_address, mac_address, hostname, device_type,
                                     first_seen, last_seen, status)
                VALUES (?, ?, ?, 'Unknown', ?, ?, 'active')
                ON CONFLICT(ip_address) DO UPDATE SET
                    mac_address=COALESCE(excluded.mac_address, devices.mac_address),
                    hostname=COALESCE(excluded.hostname, devices.hostname),
                    last_seen=excluded.last_seen, status='active'
            """, (device["ip_address"], device.get("mac_address"),
                  device.get("hostname"), now, now))
    return jsonify({
        "status": "completed", "method": snapshot["method"],
        "devices_observed": len(snapshot["devices"]),
        "captured_at": snapshot["captured_at"],
        "network": snapshot["network"],
        "message": "Neighbor cache processed. No active subnet scan was performed."
    })

@app.get("/api/devices")
def devices():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, ip_address, mac_address, hostname, device_type, "
            "first_seen, last_seen, status FROM devices ORDER BY last_seen DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

@app.get("/api/devices/<int:device_id>")
def device_detail(device_id):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM devices WHERE id = ?", (device_id,)).fetchone()
    if row is None:
        return jsonify({"error": "Device not found"}), 404
    return jsonify(dict(row))

@app.get("/api/alerts")
def alerts():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, severity, title, description, status, created_at "
            "FROM alerts ORDER BY created_at DESC LIMIT 20"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    init_db()
    # Keep the development API on loopback; do not expose it to the LAN.
    app.run(host="127.0.0.1", port=5000, debug=False)
