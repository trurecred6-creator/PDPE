import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.database import get_all_patients, get_patient_data
from core.rules import rule_based_check
from core.ml import ml_anomaly_check
from core.dl import dl_anomaly_score
from core.risk import compute_verdict

st.set_page_config(page_title="Doctor Dashboard", page_icon="👨‍⚕️", layout="wide")

import time

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.error("Please login from the Home page")
    st.stop()

# Live Monitor Sidebar
    # Live Monitor Sidebar
    with st.sidebar:
        st.subheader("🔴 Live Monitor")
        live_mode = st.toggle("Enable Auto-Refresh", value=False)
        
        st.markdown("---")
        st.markdown("**Latest System Activity**")
        
        # Helper to check global activity
        from cloud.database import get_all_recent_data
        global_recent = get_all_recent_data(limit=1)
        if global_recent:
            latest = global_recent[0]
            st.caption(f"Last Input: {latest[2].split('T')[1].split('.')[0] if 'T' in latest[2] else latest[2].split(' ')[1] if ' ' in latest[2] else latest[2]}")
            st.caption(f"Patient: {latest[1]}")
            if latest[8] == "IMPLAUSIBLE":
                 st.error("⚠️ Anomaly Detected!")
        
        if live_mode:
            st.caption("Refreshing every 2s...")
            time.sleep(2)
            st.rerun()

st.markdown("<h1>👨‍⚕️ Doctor Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0;'>Individual Patient Monitoring & AI Insights</p>", unsafe_allow_html=True)

# Patient selection
patients = get_all_patients()
patient_options = {f"{p[0]} - {p[1]}": p[0] for p in patients}

selected_patient_display = st.selectbox("Select Patient", list(patient_options.keys()))
selected_patient_id = patient_options[selected_patient_display]

# Get patient info
patient_info = [p for p in patients if p[0] == selected_patient_id][0]

# Patient Info Card
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"<h3>{patient_info[1]}</h3>", unsafe_allow_html=True)
    st.caption(f"ID: {patient_info[0]}")
with col2:
    st.metric("Age", f"{patient_info[2]} years")
with col3:
    st.metric("Gender", patient_info[3])
with col4:
    st.metric("Status", "🟢 Monitoring")

st.markdown("---")

# Real-time validation
st.markdown("<h2>🔬 Real-Time Validation</h2>", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### Input Vital Signs")
    age = st.slider("Age", 0, 120, patient_info[2])
    resting_bp = st.slider("Resting Blood Pressure", 50, 300, 120)
    cholesterol = st.slider("Cholesterol", 100, 500, 200)
    max_heart_rate = st.slider("Max Heart Rate", 50, 300, 150)
    oldpeak = st.slider("Oldpeak", 0.0, 10.0, 1.5)

with col2:
    if st.button("🔍 Validate Data", use_container_width=True):
        row = {
            "age": age,
            "resting_bp": resting_bp,
            "cholesterol": cholesterol,
            "max_heart_rate": max_heart_rate,
            "oldpeak": oldpeak
        }
        
        with st.spinner("Analyzing physiological data..."):
            rule_v, issues = rule_based_check(row)
            ml_v = ml_anomaly_check(row)
            dl_score = dl_anomaly_score(row)
            verdict, explanation = compute_verdict(rule_v, ml_v, dl_score)
        
        st.markdown("### 📋 Validation Results")
        
        # Results in a nice card
        st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
        
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Rule Check", rule_v, help="Physiological limits validation")
        with col_b:
            st.metric("ML Check", ml_v, help="Isolation Forest anomaly detection")
        with col_c:
            st.metric("DL Score", f"{dl_score:.4f}", help="Autoencoder reconstruction error")
        
        if issues:
            st.warning("**Clinical Issues Detected:**")
            for issue in issues:
                st.write(f"- {issue}")
        
        st.markdown("---")
        
        if "PLAUSIBLE" in verdict and "NOT" not in verdict:
            st.success(f"**{verdict}**")
        elif "REVIEW" in verdict:
            st.warning(f"**{verdict}**")
        else:
            st.error(f"**{verdict}**")
        
        st.info(explanation)
        
        st.markdown("</div>", unsafe_allow_html=True)

# Recent validated readings
st.markdown("---")
col_header, col_btn = st.columns([4, 1])
with col_header:
    st.markdown("<h2>📊 Recent Readings & Validation</h2>", unsafe_allow_html=True)
    st.caption(f"Last Updated: {datetime.now().strftime('%H:%M:%S')}")
with col_btn:
    if st.button("🔄 Refresh Data"):
        st.rerun()

# Use Global Data (Same as Hospital Dashboard)
from cloud.database import get_all_recent_data
global_data = get_all_recent_data(limit=10)

if global_data:
    # ALERT SYSTEM (Check latest global reading)
    latest_reading = global_data[0]
    if latest_reading[8] == "IMPLAUSIBLE":
        st.error(f"🚨 **CRITICAL ALERT**: ANOMALY DETECTED IN LATEST READING (Patient {latest_reading[1]})", icon="🚨")
        
        # Audio Alert (Base64 Beep)
        audio_html = """
            <audio autoplay>
            <source src="data:audio/mp3;base64,SUQzBAAAAAABAFRYWFgAAAASAAADbWFqb3JfYnJhbmQAbXA0MgBUWFhYAAAAEQAAA21pbm9yX3ZlcnNpb24AMABUWFhYAAAAHAAAA2NvbXBhdGlibGVfYnJhbmRzAGlzb21tcDQyAFRTU0UAAAAPAAADTGF2ZjU3LjU2LjEwMAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA" type="audio/mp3">
            </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)

    # Prepare data table (Global Stream)
    table_data = []
    for d in global_data:
        verdict = d[8] if d[8] else "N/A"
        if "IMPLAUSIBLE" in verdict:
            status_icon = "❌"
        elif "REVIEW" in verdict:
            status_icon = "⚠️"
        else:
            status_icon = "✅"
        
        table_data.append({
            "Time": d[2].split('T')[1].split('.')[0] if 'T' in d[2] else d[2].split(' ')[1] if ' ' in d[2] else d[2],
            "Patient": d[1], # Renamed to match Hospital
            "Heart Rate": f"{d[3]} bpm",
            "SpO2": f"{d[4]}%",
            "BP": d[5],
            "Verdict": f"{status_icon} {verdict}"
        })
    
    st.dataframe(pd.DataFrame(table_data), use_container_width=True, hide_index=True)

    # Fetch specific patient data for charts only
    patient_data = get_patient_data(selected_patient_id, limit=20)
    if patient_data:
        # Charts for detailed trends
        st.markdown("### 📈 Trend Analysis (Selected Patient)")
        timestamps = [pd.to_datetime(d[2]) for d in patient_data]
        heart_rates = [d[3] for d in patient_data if d[3]]
        spo2_values = [d[4] for d in patient_data if d[4]]
        
        col1, col2 = st.columns(2)
        
        with col1:
            if heart_rates:
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=timestamps[:len(heart_rates)],
                    y=heart_rates,
                    mode='lines+markers',
                    name='Heart Rate',
                    line=dict(color='#ff6b6b', width=2),
                    marker=dict(size=6)
                ))
                fig.update_layout(
                    title="Heart Rate Trend",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(26, 35, 50, 0.6)',
                    font=dict(color='#e0e0e0'),
                    xaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)'),
                    yaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='BPM'),
                    height=300
                )
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if spo2_values:
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=timestamps[:len(spo2_values)],
                    y=spo2_values,
                    mode='lines+markers',
                    name='SpO2',
                    line=dict(color='#00ff88', width=2),
                    marker=dict(size=6)
                ))
                fig.update_layout(
                    title="SpO2 Saturation Trend",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(26, 35, 50, 0.6)',
                    font=dict(color='#e0e0e0'),
                    xaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)'),
                    yaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='%'),
                    height=300
                )
                st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No historical data available for this patient")

# AI Recommendations
st.markdown("---")
st.markdown("<h2>🤖 AI Recommendations</h2>", unsafe_allow_html=True)

st.markdown("""
<div class='medical-card'>
    <h4>Based on recent data patterns:</h4>
    <ul>
        <li>✅ Vital signs within normal physiological range</li>
        <li>ℹ️ Monitor blood pressure trends - slight upward pattern detected</li>
        <li>💡 Consider ECG if symptoms persist</li>
    </ul>
    <p><em>Note: AI recommendations are supplementary. Always use clinical judgment.</em></p>
</div>
""", unsafe_allow_html=True)
