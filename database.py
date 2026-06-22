# database.py
# This file handles all data storage for the Clinic Queue System
# Uses SQLite - a lightweight database built into Python

import sqlite3
from datetime import datetime, date
import random

# The name of our database file
DATABASE_NAME = "clinic.db"

# ─── FUNCTION 1: Connect to the database ───
def connect():
    return sqlite3.connect(DATABASE_NAME)

# ─── FUNCTION 2: Create the tables ───
def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            age INTEGER NOT NULL,
            complaint TEXT NOT NULL,
            contact TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_date DATE NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# ─── FUNCTION 3: Add default login user ───
def create_default_user():
    conn = connect()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO users (username, password)
            VALUES (?, ?)
        """, ("admin", "clinic123"))
        conn.commit()
    except sqlite3.IntegrityError:
        pass  # User already exists, no problem
    conn.close()

# ─── FUNCTION 4: Check login credentials ───
def check_login(username, password):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (username, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None

# ─── FUNCTION 5: Add a patient ───
def add_patient(full_name, gender, age, complaint, contact, status="Pending"):
    conn = connect()
    cursor = conn.cursor()
    today = date.today().strftime("%Y-%m-%d")
    cursor.execute("""
        INSERT INTO patients (full_name, gender, age, complaint, contact, status, created_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (full_name, gender, age, complaint, contact, status, today))
    conn.commit()
    conn.close()

# ─── FUNCTION 6: Get all patients ───
def get_all_patients():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    results = cursor.fetchall()
    conn.close()
    return results

# ─── FUNCTION 7: Search patients ───
def search_patients(keyword):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM patients
        WHERE full_name LIKE ? OR contact LIKE ? OR status LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    results = cursor.fetchall()
    conn.close()
    return results

# ─── FUNCTION 8: Filter patients ───
def filter_patients(gender=None, status=None):
    conn = connect()
    cursor = conn.cursor()
    query = "SELECT * FROM patients WHERE 1=1"
    params = []
    if gender and gender != "All":
        query += " AND gender=?"
        params.append(gender)
    if status and status != "All":
        query += " AND status=?"
        params.append(status)
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

# ─── FUNCTION 9: Load 20 sample patients ───
def load_sample_data():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM patients")
    count = cursor.fetchone()[0]
    conn.close()

    if count >= 20:
        return  # Already has data, don't add again

    sample_patients = [
        ("Aminata Koroma", "Female", 34, "Fever and headache", "076-123456", "Active", "2026-01-05"),
        ("Mohamed Sesay", "Male", 45, "Chest pain", "077-234567", "Pending", "2026-01-12"),
        ("Fatmata Bangura", "Female", 28, "Malaria symptoms", "078-345678", "Active", "2026-01-20"),
        ("Ibrahim Kamara", "Male", 52, "High blood pressure", "079-456789", "Inactive", "2026-02-03"),
        ("Isatu Conteh", "Female", 19, "Stomach pain", "076-567890", "Pending", "2026-02-10"),
        ("Sorie Turay", "Male", 38, "Diabetes checkup", "077-678901", "Active", "2026-02-18"),
        ("Mariama Jalloh", "Female", 61, "Joint pain", "078-789012", "Active", "2026-02-25"),
        ("Abdul Kargbo", "Male", 29, "Malaria", "079-890123", "Pending", "2026-03-04"),
        ("Hawa Mansaray", "Female", 47, "Eye infection", "076-901234", "Inactive", "2026-03-11"),
        ("Lansana Fofanah", "Male", 33, "Back pain", "077-012345", "Active", "2026-03-19"),
        ("Adama Dumbuya", "Female", 55, "Typhoid", "078-123456", "Pending", "2026-04-02"),
        ("Bockarie Lahai", "Male", 41, "Skin rash", "079-234567", "Active", "2026-04-09"),
        ("Kadiatu Bah", "Female", 24, "Prenatal checkup", "076-345678", "Active", "2026-04-16"),
        ("Samuel Johnson", "Male", 67, "Heart checkup", "077-456789", "Inactive", "2026-04-23"),
        ("Tenneh Koroma", "Female", 31, "Anemia", "078-567890", "Pending", "2026-05-01"),
        ("Alhaji Sesay", "Male", 50, "Malaria treatment", "079-678901", "Active", "2026-05-08"),
        ("Memunatu Bangura", "Female", 22, "Headache", "076-789012", "Active", "2026-05-15"),
        ("David Kamara", "Male", 44, "Wound dressing", "077-890123", "Pending", "2026-05-22"),
        ("Sia Turay", "Female", 36, "Blood pressure", "078-901234", "Inactive", "2026-06-01"),
        ("Brima Conteh", "Male", 58, "Diabetes follow-up", "079-012345", "Active", "2026-06-10"),
    ]

    conn = connect()
    cursor = conn.cursor()
    for p in sample_patients:
        cursor.execute("""
            INSERT INTO patients (full_name, gender, age, complaint, contact, status, created_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, p)
    conn.commit()
    conn.close()
    print("✅ Sample data loaded successfully!")

# ─── FUNCTION 10: Setup everything ───
def setup_database():
    create_tables()
    create_default_user()
    load_sample_data()
    print("✅ Database ready!")