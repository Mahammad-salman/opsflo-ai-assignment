
import sqlite3
from pathlib import Path


# Define the database folder and database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "maintenance.db"


def get_connection():
    """
    Create the database folder if needed
    and return a SQLite database connection.
    """

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """
    Create the maintenance complaints table
    if it does not already exist.
    """

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                explanation TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_complaint(result):
    """
    Store a validated maintenance result in SQLite
    and return its generated record ID.
    """

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO maintenance_complaints (
                complaint,
                category,
                priority,
                explanation
            )
            VALUES (?, ?, ?, ?)
        """, (
            result.complaint,
            result.category,
            result.priority,
            result.explanation
        ))

        return cursor.lastrowid


def get_all_complaints():
    """
    Retrieve all stored maintenance complaints.
    """

    with get_connection() as connection:
        cursor = connection.execute("""
            SELECT id, complaint, category, priority, explanation, created_at
            FROM maintenance_complaints
            ORDER BY id DESC
        """)

        return cursor.fetchall()
