import time
import math
import random
import requests

# The target endpoint exposed by our FastAPI backbone in Step 1
API_URL = "http://127.0.0.1:8000/api/v1/evaluate"

def run_scada_simulator():
    print("🏭 Industrial SCADA & Permit Simulation Engine Active")
    print(f"📡 Streaming telemetry frames to: {API_URL}")
    print("Press Ctrl+C to stop the simulation stream.\n")
    
    iteration = 0
    
    while True:
        iteration += 1
        
        # --- Sector 1: Normal baseline environment ---
        # Gas remains low and fluctuates naturally; no active permits.
        s1_gas = 8.5 + (math.sin(iteration * 0.1) * 1.5) + random.uniform(-0.3, 0.3)
        s1_pressure = 98.2 + random.uniform(-0.5, 0.5)
        
        # --- Sector 4: The Target Demo Zone ---
        # We simulate a progressive structural anomalies/leak profile over time
        s4_pressure = 104.5 + (math.sin(iteration * 0.08) * 3.2) + random.uniform(-0.6, 0.6)
        
        if iteration < 15:
            # Stage 1: Completely normal background readings
            s4_gas = 12.0 + random.uniform(-0.8, 0.8)
            active_permit = False
        elif 15 <= iteration < 30:
            # Stage 2: Maintenance window opens. Permit goes active, gas is still safe.
            s4_gas = 14.5 + random.uniform(-0.5, 0.5)
            active_permit = True
        else:
            # Stage 3: Micro-leak occurs. Gas level creeps up to ~38 ppm.
            # This is critical because 38 ppm is BELOW the standard 50 ppm hardware alarm,
            # but highly dangerous when combined with the active permit.
            s4_gas = min(42.0, 14.5 + (iteration - 30) * 1.5 + random.uniform(-0.4, 0.4))
            active_permit = True

        # Package data into dataframes matching the Pydantic models from Step 1
        telemetry_frames = [
            {
                "zone_id": "Sector 1",
                "gas_concentration_ppm": round(s1_gas, 2),
                "pressure_psi": round(s1_pressure, 2),
                "active_hot_work_permit": False
            },
            {
                "zone_id": "Sector 4",
                "gas_concentration_ppm": round(s4_gas, 2),
                "pressure_psi": round(s4_pressure, 2),
                "active_hot_work_permit": active_permit
            }
        ]

        # Dispatch payloads sequentially via HTTP POST requests
        print(f"--- Telemetry Broadcast Frame #{iteration} ---")
        for payload in telemetry_frames:
            try:
                response = requests.post(API_URL, json=payload, timeout=2)
                
                if response.status_code == 200:
                    data = response.json()
                    score = data["compound_risk_score"]
                    status = data["status_level"]
                    
                    # Highlight responses depending on severity
                    if status == "CRITICAL":
                        print(f"🚨 [CRITICAL ALERT] {data['zone_id']} -> Risk Score: {score}%")
                        print(f"   Status Info: {data['recommended_action']}\n")
                    elif status == "WARNING":
                        print(f"⚠️ [WARNING STATE]  {data['zone_id']} -> Risk Score: {score}%")
                        print(f"   Status Info: {data['recommended_action']}\n")
                    else:
                        print(f"✅ [NOMINAL SAFE]   {data['zone_id']} -> Risk Score: {score}%")
                        
            except requests.exceptions.ConnectionError:
                print("❌ API Unreachable. Verify that your FastAPI server is running (`uvicorn api.main:app --reload`)")
                print("Re-attempting stream loop in 5 seconds...\n")
                time.sleep(3)
                break
                
        time.sleep(2)  # Ingest a sample point every 2 seconds to simulate a live modbus poll

if __name__ == "__main__":
    try:
        run_scada_simulator()
    except KeyboardInterrupt:
        print("\n🛑 Simulation terminated cleanly by user request.")