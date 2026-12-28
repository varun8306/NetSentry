import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "netsentry.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT NOT NULL UNIQUE,
            mac_address TEXT,
            hostname TEXT,
            device_type TEXT DEFAULT 'Unknown',
            first_seen TEXT DEFAULT CURRENT_TIMESTAMP,
            last_seen TEXT DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'observed'
        );
        CREATE TABLE IF NOT EXISTS traffic_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT, destination_ip TEXT, protocol TEXT,
            packet_size INTEGER, captured_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            severity TEXT NOT NULL, title TEXT NOT NULL, description TEXT,
            status TEXT DEFAULT 'open', created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """)
        # Upgrade databases created by Phase 1 without losing existing rows.
        columns = {row["name"] for row in conn.execute("PRAGMA table_info(devices)")}
        if "first_seen" not in columns:
            conn.execute("ALTER TABLE devices ADD COLUMN first_seen TEXT")
            conn.execute("UPDATE devices SET first_seen = COALESCE(last_seen, CURRENT_TIMESTAMP)")
        if "status" not in columns:
            conn.execute("ALTER TABLE devices ADD COLUMN status TEXT DEFAULT 'observed'")
        if "last_seen" not in columns:
            conn.execute("ALTER TABLE devices ADD COLUMN last_seen TEXT")
