import streamlit as st

# Page configuration
st.set_page_config(
    page_title="PDPE - Physiological Data Plausibility Engine",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Medical Theme CSS
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Background - Medical Dark Theme */
    .main {
        background: linear-gradient(135deg, #0a1929 0%, #1a2332 50%, #0d1b2a 100%);
        color: #e0e0e0;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f1419 0%, #1a2332 100%);
        border-right: 2px solid #00d9ff;
    }
    
    [data-testid="stSidebar"] .css-1d391kg {
        color: #00d9ff;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #00d9ff;
        font-weight: 600;
        text-shadow: 0 0 20px rgba(0, 217, 255, 0.3);
    }
    
    h1 {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    /* Metric Cards */
    [data-testid="stMetric"] {
        background: rgba(26, 35, 50, 0.8);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(0, 217, 255, 0.3);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
    }
    
    [data-testid="stMetric"] label {
        color: #a0a0a0 !important;
        font-size: 0.9rem;
        font-weight: 500;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #00d9ff !important;
        font-size: 2rem;
        font-weight: 700;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #00d9ff 0%, #0099cc 100%);
        color: #0a1929;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 217, 255, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 217, 255, 0.5);
        background: linear-gradient(135deg, #00e5ff 0%, #00b3e6 100%);
    }
    
    /* Data Frames */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid rgba(0, 217, 255, 0.2);
    }
    
    /* Info/Success/Warning/Error Boxes */
    .stAlert {
        border-radius: 10px;
        border-left: 4px solid;
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #00d9ff 0%, #00ff88 100%);
    }
    
    /* Sliders */
    .stSlider > div > div > div > div {
        background: #00d9ff;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: rgba(26, 35, 50, 0.6);
        border: 2px dashed rgba(0, 217, 255, 0.4);
        border-radius: 15px;
        padding: 20px;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(26, 35, 50, 0.6);
        border-radius: 10px;
        color: #00d9ff !important;
        font-weight: 600;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(26, 35, 50, 0.4);
        border-radius: 10px;
        padding: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(26, 35, 50, 0.6);
        border-radius: 8px;
        color: #a0a0a0;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d9ff 0%, #0099cc 100%);
        color: #0a1929;
    }
    
    /* Custom Card Class */
    .medical-card {
        background: rgba(26, 35, 50, 0.8);
        border-radius: 15px;
        padding: 25px;
        border: 1px solid rgba(0, 217, 255, 0.3);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
    }
    
    /* Pulse Animation for Live Indicators */
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.5;
        }
    }
    
    .live-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        background: #00ff88;
        border-radius: 50%;
        animation: pulse 2s ease-in-out infinite;
        margin-right: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Session state initialization
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'role' not in st.session_state:
    st.session_state.role = None

# Authentication function
def authenticate(username, password):
    """Simple authentication (demo purposes)"""
    # In production, use proper password hashing and database
    users = {
        'doctor': {'password': 'doctor123', 'role': 'Doctor'},
        'admin': {'password': 'admin123', 'role': 'Administrator'},
        'auditor': {'password': 'audit123', 'role': 'Auditor'}
    }
    if username in users and users[username]['password'] == password:
        return True, users[username]['role']
    return False, None

# Login Page
if not st.session_state.authenticated:
    st.markdown("<h1 style='text-align: center;'>🏥 PDPE Login</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #a0a0a0;'>Physiological Data Plausibility Engine</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        
        if st.button("🔐 Login", use_container_width=True):
            success, role = authenticate(username, password)
            if success:
                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.role = role
                st.rerun()
            else:
                st.error("Invalid credentials. Try: doctor/doctor123, admin/admin123, or auditor/audit123")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.info("**Demo Credentials:**\n- Doctor: `doctor` / `doctor123`\n- Admin: `admin` / `admin123`\n- Auditor: `auditor` / `audit123`")

else:
    # Main Application Header
    col1, col2, col3 = st.columns([1, 3, 1])
    with col1:
        st.markdown(f"<h3>👤 {st.session_state.username}</h3>", unsafe_allow_html=True)
        st.caption(f"Role: {st.session_state.role}")
    with col2:
        st.markdown("<h1 style='text-align: center;'>🫀 PDPE System</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #a0a0a0;'>Physiological Data Plausibility Engine</p>", unsafe_allow_html=True)
    with col3:
        if st.button("🚪 Logout"):
            st.session_state.authenticated = False
            st.session_state.username = None
            st.session_state.role = None
            st.rerun()
    
    st.markdown("---")
    
    # Welcome message
    st.markdown("""
        <div class='medical-card'>
            <h2>Welcome to the PDPE System</h2>
            <p>This multi-page application provides comprehensive physiological data validation and monitoring.</p>
            <p><strong>Navigate using the sidebar to access:</strong></p>
            <ul>
                <li>🏥 <strong>Hospital Dashboard</strong> - System overview and multi-patient monitoring</li>
                <li>👨‍⚕️ <strong>Doctor Dashboard</strong> - Individual patient monitoring and AI insights</li>
                <li>📊 <strong>Audit & Logging</strong> - Compliance tracking and access logs</li>
                <li>🔬 <strong>Edge Device Simulator</strong> - Sensor simulation and data transmission</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    # System Status
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("System Status", "🟢 Online")
    with col2:
        st.metric("Active Patients", "3")
    with col3:
        st.metric("Data Points Today", "2,847")
    with col4:
        st.metric("Security", "🔐 Encrypted")
