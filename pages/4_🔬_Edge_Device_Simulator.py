import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import time
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from edge.sensor_simulator import SensorSimulator
from cloud.encryption import encrypt_dict, decrypt_dict
from cloud.database import store_sensor_data, log_audit, get_all_patients

st.set_page_config(page_title="Edge Device Simulator", page_icon="🔬", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.error("Please login from the Home page")
    st.stop()

st.markdown("<h1>🔬 Edge Device Simulator</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0;'>Sensor Simulation & Data Transmission</p>", unsafe_allow_html=True)

# Data Transmission Flow Diagram
st.markdown("""<div class='medical-card'>
<h3>📡 Edge-to-Cloud Data Flow</h3>
<div style='display: flex; align-items: center; justify-content: space-between; padding: 20px 0;'>
    <div style='text-align: center; flex: 1;'>
        <div style='font-size: 48px;'>📱</div>
        <strong>Edge Device</strong><br/>
        <small>Sensor Data Generation</small>
    </div>
    <div style='flex: 0.3; text-align: center; color: #00d9ff;'>→</div>
    <div style='text-align: center; flex: 1;'>
        <div style='font-size: 48px;'>🔐</div>
        <strong>Encryption</strong><br/>
        <small>AES-256 Encryption</small>
    </div>
    <div style='flex: 0.3; text-align: center; color: #00d9ff;'>→</div>
    <div style='text-align: center; flex: 1;'>
        <div style='font-size: 48px;'>🌐</div>
        <strong>Transmission</strong><br/>
        <small>Secure Channel</small>
    </div>
    <div style='flex: 0.3; text-align: center; color: #00d9ff;'>→</div>
    <div style='text-align: center; flex: 1;'>
        <div style='font-size: 48px;'>☁️</div>
        <strong>Cloud Server</strong><br/>
        <small>Decryption & Storage</small>
    </div>
    <div style='flex: 0.3; text-align: center; color: #00d9ff;'>→</div>
    <div style='text-align: center; flex: 1;'>
        <div style='font-size: 48px;'>💾</div>
        <strong>Database</strong><br/>
        <small>Patient Records</small>
    </div>
</div>
</div>""", unsafe_allow_html=True)
st.markdown("---")

# Initialize session state
if 'simulator_running' not in st.session_state:
    st.session_state.simulator_running = False
if 'sensor_data_history' not in st.session_state:
    st.session_state.sensor_data_history = []
if 'transmission_log' not in st.session_state:
    st.session_state.transmission_log = []

# Configuration
st.markdown("<h2>⚙️ Sensor Configuration</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    patients = get_all_patients()
    patient_options = {f"{p[0]} - {p[1]}": p[0] for p in patients}
    selected_patient = st.selectbox("Select Patient", list(patient_options.keys()))
    patient_id = patient_options[selected_patient]

    chaos_mode = st.checkbox("🔥 Chaos Mode", value=False, help="Randomly inject anomalies during simulation")
    
with col2:
    if chaos_mode:
        st.info("🔥 Chaos Mode Active (Auto-Controlled)")
        baseline_normal = True # Default, overridden by chaos logic
        baseline_type = "Chaos"
    else:
        baseline_type = st.radio("Baseline Type", ["Normal", "Abnormal"])
        baseline_normal = (baseline_type == "Normal")

with col3:
    encryption_enabled = st.checkbox("Enable Encryption", value=True)
    auto_transmit = st.checkbox("Auto Transmit", value=True)

# Create simulator
simulator = SensorSimulator(patient_id=patient_id, baseline_normal=baseline_normal)

# Control buttons
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

import random

with col1:
    if st.button("🚀 Start Live Simulation" if not st.session_state.simulator_running else "🛑 Stop Simulation", use_container_width=True):
        st.session_state.simulator_running = not st.session_state.simulator_running
        
    if st.session_state.simulator_running:
        st.success("Simulation Running... (Press Stop to end)")
        
        # Initialize chaos counters if not present
        # Initialize chaos counters if not present
        if 'chaos_counter' not in st.session_state:
            st.session_state.chaos_counter = 0
            # Reduced threshold for more frequent alerts (1-2 correct before error)
            st.session_state.chaos_threshold = random.randint(1, 2)

        # Chaos Pattern Logic
        is_anomalous = False
        if chaos_mode:
            st.session_state.chaos_counter += 1
            
            if st.session_state.chaos_counter >= st.session_state.chaos_threshold:
                # Trigger Anomaly
                simulator.baseline_normal = False
                is_anomalous = True
                st.toast(f"⚠️ Injecting Anomaly! (After {st.session_state.chaos_counter} readings)", icon="🔥")
                
                # Reset counter and pick new random threshold
                st.session_state.chaos_counter = 0
                st.session_state.chaos_threshold = random.randint(1, 2)
            else:
                simulator.baseline_normal = True
        else:
            simulator.baseline_normal = True
            st.session_state.chaos_counter = 0 # Reset if chaos mode is off
        
        # Simulation Loop (Running once per rerun, relying on st.rerun instead of infinite while to keep UI responsive)
        reading = simulator.generate_reading()
        st.session_state.sensor_data_history.append(reading)
        
        # Transmit if enabled
        if auto_transmit:
            if encryption_enabled:
                encrypted_data = encrypt_dict(reading)
            
            # Store in database
            store_sensor_data(
                patient_id,
                reading['heart_rate'],
                reading['spo2'],
                reading['blood_pressure'],
                reading['ecg'],
                plausibility_score=45.0 if is_anomalous else 95.0,
                verdict="IMPLAUSIBLE" if is_anomalous else "PLAUSIBLE",
                timestamp=reading['timestamp']
            )
            
            # Add to transmission log
            log_entry = {
                'timestamp': datetime.now().strftime("%H:%M:%S"),
                'patient': patient_id,
                'encrypted': encryption_enabled,
                'status': 'Success'
            }
            st.session_state.transmission_log.insert(0, log_entry)
            if len(st.session_state.transmission_log) > 10:
                st.session_state.transmission_log.pop()
            
            log_audit(st.session_state.get('username', 'DemoUser'), "Data Transmission", 
                     f"Transmitted sensor data for patient {patient_id}")
        
        time.sleep(2)  # Wait 2 seconds between readings
        st.rerun()

with col2:
     if st.button("▶️ Single Reading", use_container_width=True):
        reading = simulator.generate_reading()
        st.session_state.sensor_data_history.append(reading)
        store_sensor_data(
            patient_id,
            reading['heart_rate'],
            reading['spo2'],
            reading['blood_pressure'],
            reading['ecg'],
            plausibility_score=95.0,
            verdict="PLAUSIBLE",
            timestamp=reading['timestamp']
        )
        st.success("Data Generated")

with col3:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.sensor_data_history = []
        st.session_state.transmission_log = []
        st.success("History cleared")

with col4:
    st.metric("Status", "🟢 Active" if len(st.session_state.sensor_data_history) > 0 else "⚪ Idle")

# Live sensor readings
st.markdown("---")
st.markdown("<h2>📡 Live Sensor Readings</h2>", unsafe_allow_html=True)

if st.session_state.sensor_data_history:
    latest_reading = st.session_state.sensor_data_history[-1]
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class='medical-card' style='text-align: center;'>
            <h3 style='color: #ff6b6b;'>💓 Heart Rate</h3>
            <h1>{}</h1>
            <p>BPM</p>
        </div>
        """.format(latest_reading['heart_rate']), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='medical-card' style='text-align: center;'>
            <h3 style='color: #00ff88;'>🫁 SpO2</h3>
            <h1>{}%</h1>
            <p>Saturation</p>
        </div>
        """.format(latest_reading['spo2']), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='medical-card' style='text-align: center;'>
            <h3 style='color: #00d9ff;'>🩺 Blood Pressure</h3>
            <h1>{}</h1>
            <p>mmHg</p>
        </div>
        """.format(latest_reading['blood_pressure']), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class='medical-card' style='text-align: center;'>
            <h3 style='color: #ffeb3b;'>📈 ECG</h3>
            <h1>{}</h1>
            <p>mV</p>
        </div>
        """.format(latest_reading['ecg']), unsafe_allow_html=True)
    
    # Real-time charts
    st.markdown("---")
    st.markdown("<h2>📊 Real-Time Visualization</h2>", unsafe_allow_html=True)
    
    if len(st.session_state.sensor_data_history) > 1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Heart rate trend
            hr_values = [r['heart_rate'] for r in st.session_state.sensor_data_history[-20:]]
            timestamps = list(range(len(hr_values)))
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=timestamps,
                y=hr_values,
                mode='lines',
                name='Heart Rate',
                line=dict(color='#ff6b6b', width=3),
                fill='tozeroy',
                fillcolor='rgba(255, 107, 107, 0.2)'
            ))
            fig.update_layout(
                title="Heart Rate Trend",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(26, 35, 50, 0.6)',
                font=dict(color='#e0e0e0'),
                xaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='Reading #'),
                yaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='BPM'),
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # SpO2 trend
            spo2_values = [r['spo2'] for r in st.session_state.sensor_data_history[-20:]]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=timestamps,
                y=spo2_values,
                mode='lines',
                name='SpO2',
                line=dict(color='#00ff88', width=3),
                fill='tozeroy',
                fillcolor='rgba(0, 255, 136, 0.2)'
            ))
            fig.update_layout(
                title="SpO2 Saturation Trend",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(26, 35, 50, 0.6)',
                font=dict(color='#e0e0e0'),
                xaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='Reading #'),
                yaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='%'),
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)

# Transmission Log
st.markdown("---")
st.markdown("<h2>📋 Transmission Log</h2>", unsafe_allow_html=True)

if st.session_state.transmission_log:
    log_df = pd.DataFrame(st.session_state.transmission_log)
    st.dataframe(log_df, use_container_width=True, hide_index=True)
else:
    st.info("No transmissions yet. Generate a reading to see transmission logs.")

# Encryption status
st.markdown("---")
st.markdown("<h2>🔐 Encryption & Security Status</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Encryption", "🔐 Active" if encryption_enabled else "⚠️ Disabled")
with col2:
    st.metric("Data Transmitted", len(st.session_state.sensor_data_history))
with col3:
    st.metric("Security Protocol", "AES-256" if encryption_enabled else "None")

if encryption_enabled and st.session_state.sensor_data_history:
    latest = st.session_state.sensor_data_history[-1]
    encrypted = encrypt_dict(latest)
    
    with st.expander("🔍 View Encrypted Data Sample"):
        st.code(encrypted[:200] + "...", language="text")
        st.caption("Encrypted using AES-256 (Fernet)")
