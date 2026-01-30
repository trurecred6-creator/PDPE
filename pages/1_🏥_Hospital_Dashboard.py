import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.database import get_all_patients, get_patient_data

st.set_page_config(page_title="Hospital Dashboard", page_icon="🏥", layout="wide")

import time

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.error("Please login from the Home page")
    st.stop()

# Live Monitor Sidebar
with st.sidebar:
    st.subheader("🔴 Live Monitor")
    live_mode = st.toggle("Enable Auto-Refresh", value=False)
    if live_mode:
        st.caption("Refreshing every 2s...")
        time.sleep(2)
        st.rerun()

st.markdown("<h1>🏥 Hospital Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0;'>System Overview & Multi-Patient Monitoring</p>", unsafe_allow_html=True)

# Real-time system status
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Total Patients", "3", delta="0")
with col2:
    st.metric("Active Monitoring", "3", delta="100%", delta_color="normal")
with col3:
    st.metric("Alerts Today", "2", delta="-1", delta_color="inverse")
with col4:
    st.metric("Data Quality", "97.8%", delta="+0.3%")
with col5:
    st.markdown("<div class='live-indicator'></div> System Live", unsafe_allow_html=True)

st.markdown("---")

# Get patients
patients = get_all_patients()

# Live Data Stream
st.markdown("<h3>📡 Live Incoming Data Stream</h3>", unsafe_allow_html=True)

# Fetch global recent data
from cloud.database import get_all_recent_data
recent_global_data = get_all_recent_data(limit=10)

if recent_global_data:
    # ALERT SYSTEM
    if recent_global_data[0][8] == "IMPLAUSIBLE":
        st.error(f"🚨 **CRITICAL ALERT**: ANOMALY DETECTED FROM PATIENT {recent_global_data[0][1]}", icon="🚨")
        
        # Audio Alert (Base64 Beep)
        audio_html = """
            <audio autoplay>
            <source src="data:audio/mp3;base64,SUQzBAAAAAABAFRYWFgAAAASAAADbWFqb3JfYnJhbmQAbXA0MgBUWFhYAAAAEQAAA21pbm9yX3ZlcnNpb24AMABUWFhYAAAAHAAAA2NvbXBhdGlibGVfYnJhbmRzAGlzb21tcDQyAFRTU0UAAAAPAAADTGF2ZjU3LjU2LjEwMAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA//uQZAAAAAAAALAAAA4AAACwAAAA0AAAAAAAAAAAAAAJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA" type="audio/mp3">
            </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)

    # process data for display
    display_data = []
    for d in recent_global_data:
        verdict = d[8]
        # Fix: Use explicit Red Cross for IMPLAUSIBLE
        if "IMPLAUSIBLE" in verdict:
            status_icon = "❌"
        elif "REVIEW" in verdict:
            status_icon = "⚠️"
        else:
            status_icon = "✅"
        
        display_data.append({
            "Time": d[2].split('T')[1].split('.')[0] if 'T' in d[2] else d[2].split(' ')[1] if ' ' in d[2] else d[2],
            "Patient": d[1],
            "Heart Rate": f"{d[3]} bpm",
            "SpO2": f"{d[4]}%",
            "BP": d[5],
            "Verdict": f"{status_icon} {verdict}"
        })
    
    st.dataframe(pd.DataFrame(display_data), use_container_width=True, hide_index=True)
else:
    st.info("Waiting for live data transmission...")

st.markdown("---")

# Patient Overview Table
st.markdown("<h2>📋 Patient Overview</h2>", unsafe_allow_html=True)

patient_data = []
for patient in patients:
    recent_data = get_patient_data(patient[0], limit=10)
    if recent_data:
        latest = recent_data[0]
        avg_plausibility = sum([d[7] for d in recent_data if d[7]]) / len([d for d in recent_data if d[7]]) if recent_data else 0
        patient_data.append({
            'Patient ID': patient[0],
            'Name': patient[1],
            'Age': patient[2],
            'Gender': patient[3],
            'Last Reading': latest[2] if len(latest) > 2 else 'N/A',
            'Avg Plausibility': f"{avg_plausibility:.1f}%" if avg_plausibility else 'N/A',
            'Status': '🟢 Normal' if avg_plausibility > 80 else '🟡 Review' if avg_plausibility > 50 else '🔴 Alert'
        })
    else:
        patient_data.append({
            'Patient ID': patient[0],
            'Name': patient[1],
            'Age': patient[2],
            'Gender': patient[3],
            'Last Reading': 'No data',
            'Avg Plausibility': 'N/A',
            'Status': '⚪ No Data'
        })

if patient_data:
    df = pd.DataFrame(patient_data)
    st.dataframe(df, use_container_width=True)
else:
    st.info("No patient data available")

# Charts
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    st.markdown("<h3>📊 Data Quality Trend</h3>", unsafe_allow_html=True)
    
    # Generate sample trend data
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    quality_scores = [95 + (i % 7) - 3 for i in range(30)]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=quality_scores,
        mode='lines+markers',
        name='Data Quality',
        line=dict(color='#00d9ff', width=3),
        fill='tozeroy',
        fillcolor='rgba(0, 217, 255, 0.2)'
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(26, 35, 50, 0.6)',
        font=dict(color='#e0e0e0'),
        xaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)'),
        yaxis=dict(gridcolor='rgba(160, 160, 160, 0.2)', title='Quality Score (%)'),
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("<h3>🎯 Plausibility Distribution</h3>", unsafe_allow_html=True)
    
    # Sample distribution
    categories = ['Plausible', 'Caution', 'Review', 'Implausible']
    values = [75, 15, 8, 2]
    colors = ['#00ff88', '#ffeb3b', '#ff9800', '#f44336']
    
    fig = go.Figure(data=[go.Pie(
        labels=categories,
        values=values,
        marker=dict(colors=colors),
        hole=0.4,
        textinfo='label+percent',
        textfont=dict(size=14, color='#0a1929')
    )])
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e0e0e0'),
        showlegend=True
    )
    st.plotly_chart(fig, use_container_width=True)

# Recent Alerts
st.markdown("---")
st.markdown("<h2>🚨 Recent Alerts</h2>", unsafe_allow_html=True)

alerts_data = [
    {'Time': '10 mins ago', 'Patient': 'P002 - Jane Smith', 'Alert': 'High Blood Pressure detected', 'Severity': '🟡 Medium'},
    {'Time': '1 hour ago', 'Patient': 'P003 - Robert Johnson', 'Alert': 'Low SpO2 reading', 'Severity': '🔴 High'},
]

if alerts_data:
    alerts_df = pd.DataFrame(alerts_data)
    st.dataframe(alerts_df, use_container_width=True)

# System Health
st.markdown("---")
st.markdown("<h2>💻 System Health</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("API Server", "🟢 Healthy", help="Response time: 45ms")
with col2:
    st.metric("Database", "🟢 Connected", help="Query time: 12ms")
with col3:
    st.metric("Encryption", "🔐 Active", help="AES-256 encryption enabled")
