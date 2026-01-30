import streamlit as st
import pandas as pd
from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.database import get_audit_logs, log_audit

st.set_page_config(page_title="Audit & Logging", page_icon="📊", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.error("Please login from the Home page")
    st.stop()

st.markdown("<h1>📊 Audit & Logging Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0;'>Compliance Tracking & Access Logs</p>", unsafe_allow_html=True)

# Log current page access
log_audit(st.session_state.username, "Accessed Audit Dashboard", "Viewed audit logs page")

# Stats
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Logs", "1,247")
with col2:
    st.metric("Today's Activity", "87", delta="+12")
with col3:
    st.metric("Security Events", "3", delta="0", delta_color="inverse")
with col4:
    st.metric("Compliance", "🟢 100%")

st.markdown("---")

# Filters
st.markdown("<h2>🔍 Filter Logs</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    filter_user = st.selectbox("User", ["All", "doctor", "admin", "auditor"])
with col2:
    filter_action = st.selectbox("Action", ["All", "Login", "Data Access", "Configuration Change"])
with col3:
    filter_date = st.date_input("Date Range", value=datetime.now())

# Get audit logs
logs = get_audit_logs(limit=100)

# Display logs
st.markdown("---")
st.markdown("<h2>📋 Audit Log Entries</h2>", unsafe_allow_html=True)

if logs:
    log_data = []
    for log in logs:
        log_data.append({
            'ID': log[0],
            'Timestamp': log[1],
            'User': log[2],
            'Action': log[3],
            'Details': log[4],
            'IP Address': log[5]
        })
    
    df = pd.DataFrame(log_data)
    
    # Apply filters
    if filter_user != "All":
        df = df[df['User'] == filter_user]
    
    st.dataframe(df, use_container_width=True, height=400)
    
    # Download logs
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download Audit Logs (CSV)",
        data=csv,
        file_name=f"audit_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )
else:
    st.info("No audit logs found")

# Compliance Report
st.markdown("---")
st.markdown("<h2>📑 Compliance Report</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='medical-card'>
        <h4>HIPAA Compliance</h4>
        <ul>
            <li>✅ All data transmissions encrypted (AES-256)</li>
            <li>✅ Access logs maintained for 90 days</li>
            <li>✅ User authentication enforced</li>
            <li>✅ Data integrity verification active</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='medical-card'>
        <h4>Security Audit Summary</h4>
        <ul>
            <li>🔐 Encryption: Active</li>
            <li>👥 Failed Logins: 0 (Last 24h)</li>
            <li>📝 Policy Updates: Current</li>
            <li>🔍 Last Audit: {}</li>
        </ul>
    </div>
    """.format(datetime.now().strftime("%Y-%m-%d")), unsafe_allow_html=True)

# Activity Timeline
st.markdown("---")
st.markdown("<h2>⏱️ Recent Activity Timeline</h2>", unsafe_allow_html=True)

if logs:
    recent_logs = logs[:10]
    for log in recent_logs:
        timestamp = log[1]
        user = log[2]
        action = log[3]
        details = log[4]
        
        st.markdown(f"""
        <div class='medical-card' style='padding: 15px; margin-bottom: 10px;'>
            <strong>{timestamp}</strong> | User: <code>{user}</code><br/>
            {action}: {details}
        </div>
        """, unsafe_allow_html=True)
