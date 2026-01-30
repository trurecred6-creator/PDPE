"""
Data seeding script to populate the database with diverse patient scenarios
Run this to add sample data with good readings, bad readings, and mixed patterns
"""

import sys
import os
import random
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cloud.database import add_patient, store_sensor_data, log_audit
from edge.sensor_simulator import SensorSimulator

def seed_patients():
    """Add diverse patient profiles"""
    patients = [
        # Existing patients (already in DB)
        # ('P001', 'John Doe', 45, 'M'),
        # ('P002', 'Jane Smith', 52, 'F'),
        # ('P003', 'Robert Johnson', 38, 'M'),
        
        # New patients with various conditions
        ('P004', 'Sarah Williams', 34, 'F'),   # Healthy young adult
        ('P005', 'Michael Brown', 67, 'M'),    # Elderly with hypertension
        ('P006', 'Emily Davis', 28, 'F'),      # Athlete - very healthy
        ('P007', 'James Miller', 71, 'M'),     # Critical - multiple issues
        ('P008', 'Lisa Anderson', 42, 'F'),    # Borderline readings
    ]
    
    print("Adding patients...")
    for patient in patients:
        try:
            add_patient(*patient)
            print(f"  ✓ Added {patient[0]} - {patient[1]}")
        except Exception as e:
            print(f"  ⚠ Patient {patient[0]} already exists or error: {e}")

def generate_historical_data(patient_id, baseline_normal, num_readings=50):
    """Generate historical sensor data for a patient"""
    print(f"\nGenerating {num_readings} readings for {patient_id} ({'Normal' if baseline_normal else 'Abnormal'})...")
    
    simulator = SensorSimulator(patient_id=patient_id, baseline_normal=baseline_normal)
    
    # Generate readings spread over the last 7 days
    now = datetime.now()
    
    for i in range(num_readings):
        # Calculate timestamp (going backwards from now)
        hours_ago = (num_readings - i) * (7 * 24 / num_readings)  # Spread over 7 days
        timestamp = now - timedelta(hours=hours_ago)
        
        # Generate sensor reading
        reading = simulator.generate_reading()
        
        # Calculate simple plausibility score based on reading
        plausibility = 95.0 if baseline_normal else random.uniform(30, 70)
        verdict = "✅ PLAUSIBLE – SAFE TO USE" if plausibility > 80 else \
                  "⚠ REVIEW REQUIRED" if plausibility > 50 else \
                  "❌ IMPLAUSIBLE – DO NOT USE"
        
        # Store in database
        store_sensor_data(
            patient_id=patient_id,
            heart_rate=reading['heart_rate'],
            spo2=reading['spo2'],
            blood_pressure=reading['blood_pressure'],
            ecg_reading=reading['ecg'],
            plausibility_score=plausibility,
            verdict=verdict
        )
    
    print(f"  ✓ Generated {num_readings} readings for {patient_id}")

def seed_database():
    """Main seeding function"""
    print("=" * 60)
    print("PDPE Database Seeding Script")
    print("=" * 60)
    
    # Add patients
    seed_patients()
    
    # Generate historical data for each patient scenario
    print("\n" + "=" * 60)
    print("Generating Historical Sensor Data")
    print("=" * 60)
    
    scenarios = [
        # Patient ID, Normal/Abnormal, Number of readings
        ('P001', True, 60),    # John Doe - Healthy readings
        ('P002', False, 50),   # Jane Smith - Some abnormal readings
        ('P003', True, 40),    # Robert Johnson - Mostly healthy
        ('P004', True, 70),    # Sarah Williams - Very healthy (young)
        ('P005', False, 55),   # Michael Brown - Hypertension patterns
        ('P006', True, 80),    # Emily Davis - Athlete (excellent vitals)
        ('P007', False, 45),   # James Miller - Critical readings
        ('P008', True, 50),    # Lisa Anderson - Borderline but acceptable
    ]
    
    for patient_id, is_normal, num_readings in scenarios:
        try:
            generate_historical_data(patient_id, is_normal, num_readings)
        except Exception as e:
            print(f"  ✗ Error for {patient_id}: {e}")
    
    # Log the seeding activity
    log_audit('system', 'Database Seeded', 'Added sample patients and historical sensor data')
    
    print("\n" + "=" * 60)
    print("✅ Database Seeding Complete!")
    print("=" * 60)
    print("\nPatient Summary:")
    print("  P001 - John Doe (45M): Normal readings")
    print("  P002 - Jane Smith (52F): Abnormal patterns")
    print("  P003 - Robert Johnson (38M): Normal readings")
    print("  P004 - Sarah Williams (34F): Healthy young adult")
    print("  P005 - Michael Brown (67M): Hypertension")
    print("  P006 - Emily Davis (28F): Athlete - excellent vitals")
    print("  P007 - James Miller (71M): Critical readings")
    print("  P008 - Lisa Anderson (42F): Borderline acceptable")
    print("\nTotal sensor readings generated: ~450")
    print("\nRestart the Streamlit app to see the new data!")

if __name__ == "__main__":
    seed_database()
