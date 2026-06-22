import os
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

class SafetyIntelligenceAgent:
    def __init__(self):
        # The engine checks for an API key. If missing, it runs in safe Mock Mode.
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.is_mock_mode = not bool(self.api_key)
        
        if not self.is_mock_mode:
            self.llm = ChatOpenAI(temperature=0.2, model="gpt-3.5-turbo")
            print("🧠 AI Engine initialized online.")
        else:
            print("⚠️ No OPENAI_API_KEY found. Running AI Engine in Mock Mode.")

        # This prompt acts as your system's regulatory knowledge base (Simulated RAG)
        self.evaluation_prompt = PromptTemplate(
            input_variables=["zone", "gas", "pressure", "permit", "risk_score"],
            template="""
            You are an autonomous Industrial Safety Supervisor strictly enforcing OISD and Factory Act guidelines.
            Evaluate the following real-time telemetry:
            - Zone: {zone}
            - Gas Level: {gas} ppm
            - Pressure: {pressure} psi
            - Active Hot-Work Permit: {permit}
            - Calculated Compound Risk Score: {risk_score}/100

            If the risk score is > 80, generate a short, decisive emergency intervention command and cite that simultaneous operations (SIMOPS) rules are violated.
            If the risk score is < 80, provide a brief routine monitoring log.
            
            Keep the response under 3 sentences. Be highly technical and authoritative.
            """
        )

    def generate_intervention(self, zone: str, gas: float, pressure: float, permit: bool, risk_score: float) -> str:
        """
        Processes the telemetry state-space and returns an AI-generated operational directive.
        """
        if self.is_mock_mode:
            # Fallback text if no API key is provided so your demo keeps working!
            if risk_score > 80:
                return f"[MOCK AI] IMMEDIATE HALT COMMAND in {zone}. Hot-work permit overlaps with sub-critical gas levels ({gas} ppm), violating OISD SIMOPS protocols. Evacuate personnel immediately."
            return f"[MOCK AI] {zone} environment nominal. Gas and pressure variables within safe control limits."

        # If API key is active, dynamically generate the response via LangChain
        chain = self.evaluation_prompt | self.llm
        response = chain.invoke({
            "zone": zone,
            "gas": round(gas, 2),
            "pressure": round(pressure, 2),
            "permit": permit,
            "risk_score": risk_score
        })
        return response.content

# Create a singleton instance to be imported by the API
ai_safety_agent = SafetyIntelligenceAgent()