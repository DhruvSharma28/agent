import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from python_a2a import A2AClient, A2AServer, run_server

# ------------------------------------------------------------
# Load environment variables
# ------------------------------------------------------------
load_dotenv()

# --- Initialize Gemini model (not directly used here but for consistency)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# ------------------------------------------------------------
# A2A Client URLs for sub-agents
# ------------------------------------------------------------
DOC_VERIFICATION_URL = "http://localhost:8001"
POLICY_ELIGIBILITY_URL = "http://localhost:8002"
DAMAGE_ANALYZER_URL = "http://localhost:8003"
SERVICE_ESTIMATOR_URL = "http://localhost:8004"
EMAIL_CONFIRMATION_URL = "http://localhost:8005"

# ------------------------------------------------------------
# Initialize A2A Clients
# ------------------------------------------------------------
doc_client = A2AClient(DOC_VERIFICATION_URL)
policy_client = A2AClient(POLICY_ELIGIBILITY_URL)
damage_client = A2AClient(DAMAGE_ANALYZER_URL)
service_client = A2AClient(SERVICE_ESTIMATOR_URL)
email_client = A2AClient(EMAIL_CONFIRMATION_URL)

# ------------------------------------------------------------
# Root Orchestrator Logic
# ------------------------------------------------------------
def handle_claim_request(request):
    """
    Root Orchestrator: Handles end-to-end insurance claim flow via A2A.
    """
    print("🤖 Root Orchestrator received request:", request)
    print("\n👋 Hello! I'm your Car Insurance Claims Assistant Agent.")
    print("Let's begin processing your claim...\n")

    # Step 1. Document Verification
    print("➡️ Sending documents to Document Verification Agent...")
    try:
        response_1 = doc_client.invoke({"task": "verify_documents"})
        print("✅ Document Verification Response:", response_1)
    except Exception as e:
        print(f"❌ Error connecting to Document Verification Agent: {e}")
        return {"status": "error", "message": "Document verification failed"}

    # Step 2. Policy Eligibility
    print("\n➡️ Sending data to Policy Eligibility Agent...")
    try:
        response_2 = policy_client.invoke({
            "task": "check_policy",
            "expiry_date": "2026-09-30"  # normally extracted from verified docs
        })
        print("✅ Policy Eligibility Response:", response_2)
    except Exception as e:
        print(f"❌ Error connecting to Policy Eligibility Agent: {e}")
        return {"status": "error", "message": "Policy eligibility check failed"}

    # Step 3. Damage Analysis
    print("\n➡️ Sending to Damage Analyzer Agent...")
    try:
        response_3 = damage_client.invoke({"task": "analyze_damage"})
        print("✅ Damage Analyzer Response received!")

        # Display detailed damage report if present
        if response_3.get("status") == "success" and "report" in response_3:
            print("\n🔍 Damage Analysis Report:")
            report = response_3["report"]
            for key, value in report.items():
                print(f"→ {key.capitalize()}: {value}")
        else:
            print("⚠️ No detailed report found in response:", response_3)

    except Exception as e:
        print(f"❌ Error connecting to Damage Analyzer Agent: {e}")
        return {"status": "error", "message": "Damage analysis failed"}

    # Step 4. Service Estimation
    print("\n➡️ Sending to Service Estimator Agent...")
    try:
        response_4 = service_client.invoke({"task": "estimate_service"})
        print("✅ Service Estimator Response received!")

        if "cost_breakdown" in response_4:
            print("\n💰 Estimated Service Cost Breakdown:")
            breakdown = response_4["cost_breakdown"]
            for key, value in breakdown.items():
                print(f"→ {key}: {value}")
        elif "total_cost" in response_4:
            print(f"\n💰 Estimated Total Cost: {response_4['total_cost']}")
        else:
            print("⚠️ No cost details found in response:", response_4)

    except Exception as e:
        print(f"❌ Error connecting to Service Estimator Agent: {e}")
        return {"status": "error", "message": "Service estimation failed"}

    # Step 5. Email Confirmation
    print("\n➡️ Sending to Email Confirmation Agent...")
    try:
        response_5 = email_client.invoke({"task": "send_confirmation"})
        print("✅ Email Confirmation Response:", response_5)
    except Exception as e:
        print(f"❌ Error connecting to Email Confirmation Agent: {e}")
        return {"status": "error", "message": "Email confirmation failed"}

    # Step 6. Final Completion Message
    print("\n============================================================")
    print("✅ Insurance claim process completed successfully!")
    print("🛠️ Damage analysis, service estimation, and email confirmation done.")
    print("📧 Confirmation email sent to user.")
    print("============================================================\n")

    # Step 7. Return structured JSON response
    return {
        "status": "done",
        "summary": "Insurance claim process completed successfully with email confirmation.",
        "responses": {
            "document_verification": response_1,
            "policy_eligibility": response_2,
            "damage_analysis": response_3,
            "service_estimation": response_4,
            "email_confirmation": response_5
        }
    }

# ------------------------------------------------------------
# Launch A2A Server for Root Agent
# ------------------------------------------------------------
if __name__ == "__main__":
    print("🚀 Starting Root Orchestrator Agent on port 8000...")
    
    server = A2AServer(
        port=8000,
        handler=handle_claim_request,
        url="http://localhost:8000"
    )
    
    run_server(server, host="0.0.0.0", port=8000)
