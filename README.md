# zero-harm-intelligence
# 🛡️ Zero-Harm Intelligence: AI-Powered Industrial Safety

**ET AI Hackathon 2026 Submission**
> **Theme:** Industrial Intelligence / Worker Safety
> **Problem Statement:** AI-Powered Industrial Safety Intelligence for Zero-Harm Operations

---

## 📖 The Problem: The "False Negative" Gap
India’s heavy industrial sector suffers from a critical systemic failure: safety data is siloed. In catastrophic incidents like the Visakhapatnam Steel Plant explosion, warning signals existed but were unacted upon. Traditional SCADA systems operate on single-sensor baselines. A minor gas leak below the critical threshold triggers no alarm. However, if there is an active hot-work permit in that exact same spatial zone, that sub-critical leak becomes a lethal threat. 

## 💡 Our Solution: Compound Risk Evaluation
Zero-Harm Intelligence is a unified AI platform that shifts industrial safety from reactive monitoring to preemptive intervention. 

By fusing continuous SCADA telemetry with digital work permits, our Multi-Agent AI framework analyzes the plant as a dynamic state-space. It detects **compound risks**—identifying overlapping hazards (SIMOPS violations) before individual hardware thresholds are breached, effectively reducing the false-negative rate that leads to fatalities.

---

## 🏗️ Technical Architecture

* **Backend Engine:** `FastAPI` + `Uvicorn` (High-performance asynchronous data routing)
* **Frontend UI:** `Streamlit` (Real-time Geospatial Safety Heatmap)
* **AI/Logic Layer:** `LangChain` / `OpenAI` (Contextual risk evaluation and automated directive generation)
* **Data Layer:** Local Python simulation streams mimicking live Modbus/SCADA polling.

### Directory Structure
```text
zero-harm-intelligence/
├── api/
│   └── main.py                 # Core routing and in-memory state tracking
├── dashboard/
│   └── app.py                  # Streamlit UI visualizer
├── data_simulation/
│   └── scada_generator.py      # Emits time-series gas/pressure telemetry
├── engine/
│   └── risk_evaluator.py       # AI Agent evaluating SIMOPS and compound risk
├── requirements.txt            
└── README.md
