from flask import Flask, jsonify, render_template
from database import init_db, get_connection

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

@app.get("/")
def dashboard():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "NetSentry API", "version": "0.1.0"})

@app.get("/api/summary")
def summary():
    with get_connection() as conn:
        devices = conn.execute("SELECT COUNT(*) FROM devices").fetchone()[0]
        alerts = conn.execute("SELECT COUNT(*) FROM alerts WHERE status = 'open'").fetchone()[0]
        events = conn.execute("SELECT COUNT(*) FROM traffic_events").fetchone()[0]
    return jsonify({
        "devices": devices,
        "open_alerts": alerts,
        "traffic_events": events,
        "monitoring": "standby"
    })

@app.get("/api/devices")
def devices():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, ip_address, mac_address, hostname, device_type, last_seen "
            "FROM devices ORDER BY last_seen DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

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
    app.run(host="127.0.0.1", port=5000, debug=True)
