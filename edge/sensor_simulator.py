import numpy as np
import time
from datetime import datetime

class SensorSimulator:
    """Simulates realistic physiological sensor data"""
    
    def __init__(self, patient_id="P001", baseline_normal=True):
        self.patient_id = patient_id
        self.baseline_normal = baseline_normal
        self.time_offset = 0
        
    def generate_heart_rate(self):
        """Generate realistic heart rate (60-100 bpm normal)"""
        if self.baseline_normal:
            base = 75
            variation = np.random.normal(0, 5)
        else:
            base = 135  # Abnormal - tachycardia
            variation = np.random.normal(0, 10)
        return int(max(40, min(200, base + variation)))
    
    def generate_spo2(self):
        """Generate blood oxygen saturation (95-100% normal)"""
        if self.baseline_normal:
            base = 98
            variation = np.random.normal(0, 1)
        else:
            base = 88  # Abnormal - hypoxia
            variation = np.random.normal(0, 2)
        return int(max(70, min(100, base + variation)))
    
    def generate_blood_pressure(self):
        """Generate blood pressure (120/80 normal)"""
        if self.baseline_normal:
            systolic = int(np.random.normal(120, 10))
            diastolic = int(np.random.normal(80, 7))
        else:
            systolic = int(np.random.normal(160, 15))  # Hypertension
            diastolic = int(np.random.normal(100, 10))
        return f"{systolic}/{diastolic}"
    
    def generate_ecg(self):
        """Generate simulated ECG amplitude"""
        if self.baseline_normal:
            return round(np.random.normal(1.0, 0.2), 2)
        else:
            return round(np.random.normal(1.8, 0.4), 2)  # Abnormal
    
    def generate_reading(self):
        """Generate a complete sensor reading"""
        return {
            'patient_id': self.patient_id,
            'timestamp': datetime.now().isoformat(),
            'heart_rate': self.generate_heart_rate(),
            'spo2': self.generate_spo2(),
            'blood_pressure': self.generate_blood_pressure(),
            'ecg': self.generate_ecg()
        }
