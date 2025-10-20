import os
from datetime import datetime
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from python_a2a import A2AServer, run_server

# -------------------------------
# Load environment variables
# -------------------------------
load_dotenv()

# -------------------------------
# Initialize Gemini model
# -------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# -------------------------------
# A2A Task Handler
# -------------------------------
def handle_task(request):
    """
    Handles A2A task for checking policy eligibility.
    """
    print("📋 [Policy Eligibility Agent] Received request:", request)
    print("🧾 Checking insurance policy eligibility...")

    # Extract expiry date from request or use a default for testing
    # In a real scenario, this would come from the request data
    expiry_input = request.get("expiry_date", "2026-09-30")  # Default test date
    
    try:
        expiry = datetime.strptime(expiry_input, "%Y-%m-%d")
        today = datetime.now()

        if expiry > today:
            message = (
                "✅ Policy is active and eligible for the claim.\n"
                "Please upload a photo of the vehicle damage to proceed with analysis."
            )
            status = "eligible"
        else:
            message = (
                "❌ Policy has expired. Claim cannot be processed."
            )
            status = "expired"
    except Exception as e:
        message = f"⚠️ Invalid date format. Please use YYYY-MM-DD. Error: {str(e)}"
        status = "error"

    # Let Gemini format a friendly response
    prompt = f"Summarize this policy check result professionally:\n{message}"
    response = llm.invoke([HumanMessage(content=prompt)])
    formatted = response.content

    print("\n🧠 AI Response:\n", formatted)
    return {
        "status": status,
        "message": formatted,
        "expiry_date": expiry_input,
        "next_agent": "DamageAnalyzerAgent" if status == "eligible" else None
    }

# -------------------------------
# Start A2A Server
# -------------------------------
if __name__ == "__main__":
    print("🚀 Starting Policy Eligibility Agent on port 8002...")
    
    # Create the server instance
    server = A2AServer(
        port=8002,
        handler=handle_task,
        url="http://localhost:8002"
    )
    
    # Use run_server() to start the server
    run_server(server, host="0.0.0.0", port=8002)