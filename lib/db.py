import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "history.db"


def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            area TEXT,
            period_months INTEGER,
            personal_rate REAL,
            national_rate REAL,
            spend_json TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_result(area, period_months, personal_rate, national_rate, spend: dict):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO results (timestamp, area, period_months, personal_rate, national_rate, spend_json) VALUES (?, ?, ?, ?, ?, ?)",
        (datetime.now().isoformat(timespec="seconds"), area, period_months, personal_rate, national_rate, json.dumps(spend)),
    )
    conn.commit()
    conn.close()


def fetch_history():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM results ORDER BY id DESC LIMIT 20").fetchall()
    conn.close()
    return [dict(r) for r in rows]