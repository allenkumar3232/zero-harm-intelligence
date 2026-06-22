import streamlit as st
import requests
import time
import pandas as pd

# Configure the visual layout
st.set_page_config(
    page_title="Zero-Harm Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/api/v1/state"

def fetch_plant_state():
    try:
        response = requests.get(API_URL, timeout=2)
        if response.status_code == 200:
            return response.json()
    except requests.exceptions.ConnectionError:
        return None
    return {}

# --- UI Header ---
st.title("🛡️ Zero-Harm Operations: Central Intelligence")
st.markdown("Real-time sensor fusion & multi-agent risk evaluation network.")
st.divider()

# Create an empty placeholder so we can overwrite the UI every second
placeholder = st.empty()

# --- The Live Update Loop ---
while True:
    state_data = fetch_plant_state()
    
    with placeholder.container():
        if not state_data:
            st.error("🔌 Disconnected from API Engine. Waiting for telemetry stream...")
        else:
            # Create a 2-column layout for Sector 1 and Sector 4
            cols = st.columns(len(state_data))
            
            for index, (zone_id, metrics) in enumerate(state_data.items()):
                with cols[index]:
                    # Dynamic Status Banners
                    if metrics["status"] == "CRITICAL":
                        st.error(f"🚨 {zone_id}: CRITICAL COMPOUND HAZARD")
                    elif metrics["status"] == "WARNING":
                        st.warning(f"⚠️ {zone_id}: ELEVATED RISK STATE")
                    else:
                        st.success(f"✅ {zone_id}: NOMINAL")
                        
                    # Telemetry Metrics
                    st.metric(label="Gas Concentration (ppm)", value=f"{metrics['gas']:.2f}")
                    st.metric(label="Structural Pressure (psi)", value=f"{metrics['pressure']:.2f}")
                    
                    permit_status = "ACTIVE (MAINTENANCE)" if metrics["permit"] else "INACTIVE"
                    st.metric(label="Digital Permit Status", value=permit_status)
                    
                    # The AI Output Box
                    st.markdown("### 🧠 AI Supervisor Directive")
                    st.info(metrics["action"])
                    
    # Poll the API every 1.5 seconds
    time.sleep(1.5)