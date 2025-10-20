from google.adk.agents import LlmAgent
from python_a2a import A2AServer, run_server
import base64
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ----------------------------------------------------
# ADK Agent Definition
# ----------------------------------------------------
damage_analyzer_agent = LlmAgent(
    name="DamageAnalyzerAgent",
    model="gemini-2.5-flash",
    description="Analyzes uploaded vehicle images to assess damage severity.",
    instruction=(
        "You are a vehicle damage assessment expert.\n"
        "When the user uploads a photo of the damaged vehicle, analyze the image carefully.\n"
        "Identify which parts are damaged and classify the severity as: minor, moderate, or major.\n\n"
        "Respond with:\n"
        "'🧾 Damage Report:\n"
        "- Severity: <level>\n"
        "- Affected Parts: <list>\n"
        "- Details: <3–4 line explanation>\n"
        "Damage analysis complete. Proceeding to ServiceEstimatorAgent.'\n\n"
        "After analysis, automatically transfer to ServiceEstimatorAgent."
    ),
)

# ----------------------------------------------------
# A2A Task Handler
# ----------------------------------------------------
def handle_task(request):
    """
    Handles A2A task for vehicle damage analysis.
    """
    print("🚗 [Damage Analyzer Agent] Received request:", request)
    print("🖼️  Analyzing vehicle damage image...")

    # Simulated damage analysis output
    analysis = {
        "severity": "Moderate",
        "affected_parts": ["Front Bumper", "Left Headlight"],
        "details": (
            "Visible frontal impact with bumper deformation and cracked left headlight. "
            "No structural damage detected."
        ),
        "recommendation": "Proceed to ServiceEstimatorAgent for cost estimation."
    }

    print("\n🧾 Damage Report:")
    for k, v in analysis.items():
        print(f"→ {k.capitalize()}: {v}")

    print("\n✅ Damage analysis complete. Transferring to ServiceEstimatorAgent.")
    return {"status": "success", "report": analysis, "next_agent": "ServiceEstimatorAgent"}

# ----------------------------------------------------
# Start A2A Server
# ----------------------------------------------------
if __name__ == "__main__":
    print("🚀 Starting Damage Analyzer Agent on port 8003...")
    
    # Create the server instance
    server = A2AServer(
        port=8003,
        handler=handle_task,
        url="http://localhost:8003"
    )
    
    # Use run_server() instead of server.start()
    run_server(server, host="0.0.0.0", port=8003)