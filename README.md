# 🏥 PDPE - Physiological Data Plausibility Engine

A comprehensive edge-to-cloud medical data validation system with multi-page dashboards, real-time monitoring, encryption, and AI-powered anomaly detection.

![System Architecture](/.gemini/antigravity/brain/787416f7-293d-4529-b11a-8c40a7f1f402/uploaded_image_1768534590347.jpg)

## 🌟 Features

### Multi-Page Dashboards
- **🏥 Hospital Dashboard**: System overview, multi-patient monitoring, alerts, and system health
- **👨‍⚕️ Doctor Dashboard**: Individual patient monitoring, real-time validation, AI insights
- **📊 Audit & Logging**: Compliance tracking, access logs, security reports
- **🔬 Edge Device Simulator**: Sensor simulation, data transmission, encryption demo

### Security & Encryption
- 🔐 End-to-end AES-256 encryption
- 👤 Role-based authentication (Doctor, Admin, Auditor)
- 📝 Complete audit trail logging
- ✅ HIPAA compliance features

### Data Processing
- ⚕️ Rule-based physiological validation
- 🤖 ML anomaly detection (Isolation Forest)
- 🧠 DL reconstruction analysis (Autoencoder - optional)
- 📊 Real-time plausibility scoring

### Visualization
- 📈 Real-time sensor data charts
- 📊 Historical trend analysis
- 🎨 Premium medical-themed UI
- 📱 Responsive design

## � Dashboard Preview

### 🏠 Home & Dashboard Overview
![Home Dashboard](assets/screenshots/home.png)

### 🏥 Hospital Monitoring
![Hospital Dashboard](assets/screenshots/hospital_dashboard.png)

### 👨‍⚕️ Doctor Interface
![Doctor Dashboard](assets/screenshots/doctor_dashboard.png)

### � Edge Device Simulator
![Edge Device Simulator](assets/screenshots/edge_simulator.png)

### �📊 Security & Audit
![Audit Dashboard](assets/screenshots/audit_dashboard.png)

## �🚀 Quick Start

### Installation
```bash
# Create virtual environment
python3 -m venv myenv

# Activate virtual environment
# On Mac/Linux:
source myenv/bin/activate
# On Windows:
# myenv\Scripts\activate

# Install dependencies (including tensorflow, plotly, etc.)
pip install -r requirements.txt
```

### Run Application
```bash
streamlit run Home.py
```

Access at: **http://localhost:8501**

> **⚠️ Mandatory**: You must **Login** via the **Home** page first to gain access to other dashboards and profiles. Direct navigation to dashboard pages without logging in will be restricted.


### Demo Credentials
- **Doctor**: `doctor` / `doctor123`
- **Admin**: `admin` / `admin123`
- **Auditor**: `auditor` / `audit123`

![Login Screen](assets/screenshots/login.png)

## 📁 Project Structure

```
PDPE_Enhanced/
├── Home.py                         # Main entry point with auth
├── pages/
│   ├── 1_🏥_Hospital_Dashboard.py
│   ├── 2_👨‍⚕️_Doctor_Dashboard.py
│   ├── 3_📊_Audit_Logging.py
│   └── 4_🔬_Edge_Device_Simulator.py
├── cloud/
│   ├── database.py                 # SQLite integration
│   └── encryption.py               # AES-256 encryption
├── edge/
│   └── sensor_simulator.py         # Physiological data simulation
├── core/
│   ├── rules.py                    # Rule-based validation
│   ├── ml.py                       # ML anomaly detection
│   ├── dl.py                       # DL analysis (optional)
│   └── risk.py                     # Risk aggregation
└── models/                         # ML/DL model files
```

## 🎯 Usage Guide

### 1. Login
- **First Step**: You must visit the **Home** (Home.py) page and login with the provided demo credentials.
- **Access Control**: Once logged in, you can then navigate to and access all other dashboards (Hospital, Doctor, Audit, etc.). Accessing these pages without a prior login on the Home page is not supported.
- Each role has access to all dashboards in this demo version.


### 2. Hospital Dashboard
- View system overview
- Monitor all patients
- Check system health and alerts

### 3. Doctor Dashboard
- Select a patient
- Input vital signs for validation
- View AI recommendations
- Analyze historical trends

### 4. Edge Device Simulator
- Select a patient
- Choose baseline type (Normal/Abnormal)
- Generate sensor readings
- Watch real-time encryption and transmission
- View live charts

### 5. Audit & Logging
- Review access logs
- Download compliance reports
- Monitor security events

## 🔧 Configuration

### Enable Deep Learning (Optional)
Edit `core/dl.py`:
```python
ENABLE_DL = True  # Default: False for performance
```

**Note**: Enabling DL adds 30-60s load time on first use.

### Database
- SQLite database auto-created at `data/patients.db`
- Pre-populated with 3 sample patients
- Automatic schema initialization

## 📊 Data Flow

### 1. Patient Side (Edge)
- Sensors generate physiological data
- Local Processing Unit validates
- Data encrypted (AES-256)

### 2. Internet Layer
- Encrypted transmission
- TLS/SSL protocol
- Data integrity verification

### 3. Hospital Side (Cloud)
- Decryption and validation
- Database storage
- Dashboard updates
- AI analysis

## 🔒 Security Features

- ✅ AES-256 encryption for data at rest and in transit
- ✅ Session-based authentication
- ✅ Role-based access control (RBAC)
- ✅ Audit logging for compliance
- ✅ Secure password handling (demo - use bcrypt in production)

## 🎨 UI Theme

Premium medical dark theme with:
- Cyan (#00d9ff) accent colors
- Glassmorphism effects
- Smooth animations
- Medical icons and indicators
- Responsive layouts

## ⚠️ Important Notes

> **This is a demonstration/prototype system**
> - Not production-ready
> - Simplified authentication
> - SQLite database (not enterprise-scale)
> - Mock encryption keys (use HSM in production)

## 📈 Performance Optimizations

- ✅ Streamlit caching for ML models
- ✅ Lazy loading for TensorFlow
- ✅ DL disabled by default for speed
- ✅ Optimized database queries
- ✅ Progress indicators for long operations

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Multi-page)
- **Database**: SQLite
- **Encryption**: Cryptography (Fernet/AES)
- **ML**: scikit-learn (Isolation Forest)
- **DL**: TensorFlow/Keras (Autoencoder)
- **Visualization**: Plotly
- **Data**: pandas, numpy

## 📝 License

MIT License - Educational/Demo purposes

## 👥 Demo Patients

- **P001**: John Doe, 45M
- **P002**: Jane Smith, 52F
- **P003**: Robert Johnson, 38M

## 🆘 Support

For issues or questions, check the implementation plan or contact the development team.

---

**Built with ❤️ for medical data validation and privacy**
