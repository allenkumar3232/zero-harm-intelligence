from fastapi import FastAPI
from pydantic import BaseModel

# Initialize the central FastAPI application
app = FastAPI(
    title="Zero-Harm Intelligence Engine",
    description="Fuses time-series SCADA data and digital permits to eliminate false negatives.",
    version="1.0"
)

# Define the data structure for incoming SCADA and operational telemetry
class TelemetryPayload(BaseModel):
    zone_id: str
    gas_concentration_ppm: float
    pressure_psi: float
    active_hot_work_permit: bool

# Define the structure of our system's response
class RiskAssessmentResponse(BaseModel):
    zone_id: str
    gas_concentration_ppm: float
    pressure_psi: float
    active_hot_work_permit: bool
    compound_risk_score: float  # Scale of 0 to 100
    status_level: str           # NOMINAL, WARNING, CRITICAL
    recommended_action: str

@app.post("/api/v1/evaluate", response_model=RiskAssessmentResponse)
async def evaluate_operational_state(payload: TelemetryPayload):
    """
    Main ingestion endpoint. Calculates real-time compound risk score 
    by analyzing telemetry against operational metadata.
    """
    # Extract values
    zone = payload.zone_id
    gas = payload.gas_concentration_ppm
    pressure = payload.pressure_psi
    has_permit = payload.active_hot_work_permit

    # Default baseline conditions (Safe State)
    risk_score = 10.0
    status = "NOMINAL"
    action = "Routine monitoring active. Continuous status verification."

    # Scenario A: Traditional Single-Sensor Thresholds (Legacy Logic)
    if gas >= 50.0 or pressure >= 120.0:
        risk_score = 90.0
        status = "WARNING"
        action = "Hardware threshold breached. Dispatch field team for manual override."

    # Scenario B: Compound Risk Intersection (The Multi-Agent Core Innovation)
    # Gas is below the dangerous hardware threshold, but a hot-work permit is live!
    elif 20.0 <= gas < 50.0 and has_permit:
        risk_score = 98.5
        status = "CRITICAL"
        action = "COMPOUND HAZARD DETECTED: Automated isolation initiated. Halt all welding permits in zone."

    # Scenario C: Heightened Awareness State
    elif 20.0 <= gas < 50.0 and not has_permit:
        risk_score = 45.0
        status = "WARNING"
        action = "Minor trace accumulation detected. Increase ventilation routing to sector."

    return RiskAssessmentResponse(
        zone_id=zone,
        gas_concentration_ppm=gas,
        pressure_psi=pressure,
        active_hot_work_permit=has_permit,
        compound_risk_score=risk_score,
        status_level=status,
        recommended_action=action
    )

@app.get("/api/v1/health")
async def health_check():
    """
    Basic endpoint to ensure the core network is running.
    """
    return {"status": "online", "engine": "active"}