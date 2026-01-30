import sqlite3
import json
from datetime import datetime
import os

DB_PATH = "data/patients.db"

def init_database():
    """Initialize the database with required tables"""
    os.makedirs("data", exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Patient profiles table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Sensor data table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            heart_rate INTEGER,
            spo2 INTEGER,
            blood_pressure TEXT,
            ecg_reading REAL,
            plausibility_score REAL,
            verdict TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
        )
    """)
    
    # Audit logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            user TEXT,
            action TEXT,
            details TEXT,
            ip_address TEXT
        )
    """)
    
    # Insert sample patients if table is empty
    cursor.execute("SELECT COUNT(*) FROM patients")
    if cursor.fetchone()[0] == 0:
        sample_patients = [
            ('P001', 'John Doe', 45, 'M'),
            ('P002', 'Jane Smith', 52, 'F'),
            ('P003', 'Robert Johnson', 38, 'M'),
        ]
        cursor.executemany("INSERT INTO patients VALUES (?, ?, ?, ?, datetime('now'))", sample_patients)
    
    conn.commit()
    conn.close()

def add_patient(patient_id, name, age, gender):
    """Add a new patient to the database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patients (patient_id, name, age, gender) VALUES (?, ?, ?, ?)",
                   (patient_id, name, age, gender))
    conn.commit()
    conn.close()

def get_all_patients():
    """Get all patients"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()
    conn.close()
    return patients

def store_sensor_data(patient_id, heart_rate, spo2, blood_pressure, ecg_reading, plausibility_score, verdict, timestamp=None):
    """Store sensor data reading"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    if timestamp:
        cursor.execute("""
            INSERT INTO sensor_data 
            (patient_id, timestamp, heart_rate, spo2, blood_pressure, ecg_reading, plausibility_score, verdict)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (patient_id, timestamp, heart_rate, spo2, blood_pressure, ecg_reading, plausibility_score, verdict))
    else:
        cursor.execute("""
            INSERT INTO sensor_data 
            (patient_id, heart_rate, spo2, blood_pressure, ecg_reading, plausibility_score, verdict)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (patient_id, heart_rate, spo2, blood_pressure, ecg_reading, plausibility_score, verdict))
        
    conn.commit()
    conn.close()

def get_patient_data(patient_id, limit=100):
    """Get recent sensor data for a patient"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM sensor_data 
        WHERE patient_id = ? 
        ORDER BY timestamp DESC 
        LIMIT ?
    """, (patient_id, limit))
    data = cursor.fetchall()
    conn.close()
    return data

def log_audit(user, action, details, ip_address="127.0.0.1"):
    """Log an audit event"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO audit_logs (user, action, details, ip_address) VALUES (?, ?, ?, ?)",
                   (user, action, details, ip_address))
    conn.commit()
    conn.close()

def get_audit_logs(limit=100):
    """Get recent audit logs"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT ?", (limit,))
    logs = cursor.fetchall()
    conn.close()
    return logs

def get_all_recent_data(limit=20):
    """Get recent sensor data for all patients"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM sensor_data 
        ORDER BY timestamp DESC 
        LIMIT ?
    """, (limit,))
    data = cursor.fetchall()
    conn.close()
    return data

# Initialize database on import
init_database()
