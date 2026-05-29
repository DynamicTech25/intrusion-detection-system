import sqlite3
import os

# =========================
# STORAGE SETUP
# =========================
os.makedirs("storage", exist_ok=True)

DB_NAME = "storage/ids.db"


# =========================
# INITIALIZE DATABASE
# =========================
def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        ip TEXT,
        rate INTEGER,
        z_score REAL,
        severity TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()

    conn.close()


# =========================
# SAVE ALERT
# =========================
def save_alert(
    alert_type,
    ip,
    rate,
    z_score,
    severity,
    timestamp
):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO alerts (
        type,
        ip,
        rate,
        z_score,
        severity,
        timestamp
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        alert_type,
        ip,
        rate,
        z_score,
        severity,
        timestamp
    ))

    conn.commit()

    conn.close()


# =========================
# GET RECENT ALERTS
# =========================
def get_recent_alerts(limit=20):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        type,
        ip,
        rate,
        z_score,
        severity,
        timestamp
    FROM alerts
    ORDER BY id DESC
    LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    alerts = []

    for row in rows:

        alerts.append({
            "type": row[0],
            "ip": row[1],
            "rate": row[2],
            "z": row[3],
            "severity": row[4],
            "time": row[5]
        })

    return alerts


# =========================
# INITIALIZE ON IMPORT
# =========================
init_db()
