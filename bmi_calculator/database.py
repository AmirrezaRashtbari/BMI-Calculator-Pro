"""SQLite persistence for BMI calculation history."""
import sqlite3
from pathlib import Path
from datetime import datetime

class HistoryDatabase:
    def __init__(self, db_path=None):
        self.db_path = str(db_path or Path.home() / ".bmi_calculator_pro.db")
        self._initialize()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _initialize(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS measurements (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    weight_kg REAL NOT NULL,
                    height_cm REAL NOT NULL,
                    bmi REAL NOT NULL,
                    category TEXT NOT NULL
                )
            """)

    def add(self, weight_kg, height_cm, bmi, category):
        with self._connect() as conn:
            conn.execute(
                """INSERT INTO measurements
                   (created_at, weight_kg, height_cm, bmi, category)
                   VALUES (?, ?, ?, ?, ?)""",
                (datetime.now().isoformat(timespec="seconds"),
                 weight_kg, height_cm, bmi, category)
            )

    def recent(self, limit=100):
        with self._connect() as conn:
            return conn.execute(
                """SELECT created_at, weight_kg, height_cm, bmi, category
                   FROM measurements ORDER BY id DESC LIMIT ?""",
                (limit,)
            ).fetchall()

    def clear(self):
        with self._connect() as conn:
            conn.execute("DELETE FROM measurements")
