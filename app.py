import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.graph_objects as go
from datetime import datetime

# --- PAGE CONFIGURATION ---
# Configuring the layout to mimic a professional industrial SCADA interface
st.set_page_config(
    page_title="Industrial Digital Twin | Siemens Target",
    layout="wide",
    page_icon="🏭"
)

# --- CSS STYLING ---
# Injecting custom CSS to achieve a dark-mode industrial aesthetic 
# similar to Siemens MindSphere interfaces
st.markdown("""
    <style>
    .metric-card {
        background-color: #0e1117;
        border: 1px solid #303030;
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- TITLE & HEADER ---
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🏭 IIoT Digital Twin Dashboard")
    st.markdown("Real-time monitoring of **Turbine-A04** with Predictive Analytics.")
with col2:
    # Replacing branding with functional status indicators
    # This looks more professional and engineering-focused
    st.success("📡 SYSTEM ONLINE")
    st.caption("Connection: Secure (TLS) | Latency: 24ms")

# --- SIDEBAR: CONTROL PANEL (HMI) ---
st.sidebar.header("🔧 Operator Controls")
st.sidebar.markdown("Simulate PLC Inputs")

# Input simulation: These sliders act as virtual PLC registers allowing user interaction
cooling_factor = st.sidebar.slider("Cooling System Power (%)", 0, 100, 50)
load_factor = st.sidebar.slider("Machine Load (%)", 0, 100, 60)
emergency_stop = st.sidebar.button("🚨 EMERGENCY STOP")

# --- SESSION STATE (Data History) ---
# Initialize session state to store time-series telemetry data
if 'history' not in st.session_state:
    st.session_state.history = pd.DataFrame(columns=['Time', 'Temp', 'Vibration', 'Power', 'Efficiency'])

# --- SIMULATION LOGIC (Physics Engine) ---
# Implementing physics-based logic to simulate real-world thermal and mechanical responses
if not emergency_stop:
    # Thermal Dynamics Model: 
    # Temperature rises linearly with Load Factor and decreases with Cooling Power
    base_temp = 50 + (load_factor * 0.5) - (cooling_factor * 0.3)
    # Adding Gaussian noise to simulate sensor fluctuations
    current_temp = base_temp + np.random.normal(0, 2)
    
    # Vibration Analysis: 
    # Introducing non-linear instability (simulated fault) when Load exceeds 80%
    # This logic triggers the predictive maintenance alerts later on
    base_vib = 2 + (load_factor / 20)
    if load_factor > 80:
        base_vib += np.random.normal(2, 0.5) # Simulating mechanical imbalance
    current_vib = base_vib + np.random.normal(0, 0.2)
    
    # Power Consumption Calculation
    current_power = (load_factor * 1.5) + (cooling_factor * 0.5)
    
    # OEE (Overall Equipment Effectiveness) Calculation:
    # Dynamic efficiency metric inversely proportional to thermal stress and mechanical vibration
    efficiency = 100 - (current_temp / 3) - (current_vib * 2)
    efficiency = max(0, min(100, efficiency)) # Clamping values between 0-100
else:
    # Safety Interlock: Reset all system states to safe values immediately upon Emergency Stop
    current_temp = 25
    current_vib = 0
    current_power = 0
    efficiency = 0
    st.sidebar.error("SYSTEM HALTED: EMERGENCY STOP ACTIVE")

# Data Aggregation: Appending new telemetry to the history buffer
timestamp = datetime.now().strftime("%H:%M:%S")
new_row = pd.DataFrame({
    'Time': [timestamp],
    'Temp': [current_temp],
    'Vibration': [current_vib],
    'Power': [current_power],
    'Efficiency': [efficiency]
})
# Keeping a rolling window of the last 30 data points for performance optimization
st.session_state.history = pd.concat([st.session_state.history, new_row]).tail(30)

# --- DASHBOARD VISUALS ---

# 1. KPI ROW (Live Metrics)
# Displaying key telemetry with delta indicators for quick anomaly detection
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Core Temperature", f"{current_temp:.1f} °C", delta=f"{current_temp-60:.1f}", delta_color="inverse")
kpi2.metric("Vibration Level", f"{current_vib:.2f} mm/s", delta=f"{current_vib-4:.2f}", delta_color="inverse")
kpi3.metric("Power Draw", f"{current_power:.1f} kW", delta=f"{load_factor-50}")
kpi4.metric("Live Efficiency", f"{efficiency:.1f} %", delta=f"{efficiency-85:.1f}")

# 2. MAIN CHARTS (Interactive Visualization)
tab1, tab2 = st.tabs(["📈 Live Telemetry", "⚠️ Anomaly Detection"])

with tab1:
    col_chart1, col_chart2 = st.columns(2)
    
    # Chart 1: Thermal Response Monitor using Plotly
    fig_temp = go.Figure()
    fig_temp.add_trace(go.Scatter(x=st.session_state.history['Time'], y=st.session_state.history['Temp'],
                    mode='lines+markers', name='Temperature', line=dict(color='#ff4b4b')))
    # Adding a visual threshold line for operators
    fig_temp.add_hline(y=80, line_dash="dot", annotation_text="Critical Limit", annotation_position="bottom right")
    fig_temp.update_layout(title="Thermal Response Monitor", height=300, margin=dict(l=20, r=20, t=40, b=20))
    col_chart1.plotly_chart(fig_temp, use_container_width=True)

    # Chart 2: Efficiency Trend Analysis
    fig_eff = go.Figure()
    fig_eff.add_trace(go.Scatter(x=st.session_state.history['Time'], y=st.session_state.history['Efficiency'],
                    mode='lines', name='Efficiency', fill='tozeroy', line=dict(color='#00CC96')))
    fig_eff.update_layout(title="Real-Time OEE (Overall Equipment Effectiveness)", height=300, margin=dict(l=20, r=20, t=40, b=20))
    col_chart2.plotly_chart(fig_eff, use_container_width=True)

with tab2:
    st.markdown("### Predictive Maintenance Logs")
    # Rule-based Anomaly Detection Logic
    if current_vib > 5:
        st.error(f"CRITICAL: High Vibration Detected ({current_vib:.2f} mm/s). Check Bearings immediately.")
    elif current_temp > 85:
        st.warning(f"WARNING: Overheating ({current_temp:.1f} °C). Inspect Cooling System.")
    else:
        st.success("System Status: NOMINAL. No anomalies detected.")
    
    st.dataframe(st.session_state.history.sort_values(by='Time', ascending=False).head(5), use_container_width=True)

# Auto-refresh mechanism to simulate real-time data streaming (1Hz frequency)
time.sleep(1)
st.rerun()