
import sqlite3
import os
from datetime import datetime
from urllib.parse import quote


DB_PATH = "database/emergency_sos.db"


def initialize_sos_database():

    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergency_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            citizen_name TEXT,
            emergency_type TEXT,
            location TEXT,
            message TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_emergency_sos(
    citizen_name,
    emergency_type,
    location,
    message
):

    initialize_sos_database()

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO emergency_reports
        (citizen_name, emergency_type, location, message, created_at)
        VALUES (?, ?, ?, ?, ?)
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


def get_emergency_reports():

    initialize_sos_database()

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM emergency_reports
        ORDER BY id DESC
    """)

    reports = cursor.fetchall()

    connection.close()

    return reports


def create_sms_link(
    phone_number,
    citizen_name,
    emergency_type,
    location,
    message
):

    sms_message = (
        f"EMERGENCY SOS ALERT\n"
        f"Name: {citizen_name}\n"
        f"Emergency: {emergency_type}\n"
        f"Location: {location}\n"
        f"Message: {message}"
    )

    encoded_message = quote(sms_message)

    return f"sms:{phone_number}?body={encoded_message}"
