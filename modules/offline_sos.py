
import sqlite3
import os
from datetime import datetime


DB_PATH = "database/offline_sos.db"


def initialize_offline_database():

    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS offline_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            citizen_name TEXT,
            emergency_type TEXT,
            location TEXT,
            message TEXT,
            status TEXT DEFAULT 'Pending',
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_offline_sos(
    citizen_name,
    emergency_type,
    location,
    message
):

    initialize_offline_database()

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO offline_reports
        (citizen_name, emergency_type, location,
         message, status, created_at)
        VALUES (?, ?, ?, ?, 'Pending', ?)
    """, (
        citizen_name,
        emergency_type,
        location,
        message,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()

    return True


def get_offline_reports():

    initialize_offline_database()

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM offline_reports
        ORDER BY id DESC
    """)

    reports = cursor.fetchall()

    connection.close()

    return reports
