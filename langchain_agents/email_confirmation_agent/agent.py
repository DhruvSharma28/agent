import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from python_a2a import A2AServer, run_server

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# Initialize Gemini model
# --------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# --------------------------------------------------
# Define the agent's task
# --------------------------------------------------
def handle_task(input_text: str):
    """Handles user message and returns Gemini's response."""
    try:
        response = llm.invoke([HumanMessage(content=input_text)])
        return {"response": response.content}
    except Exception as e:
        return {"error": str(e)}

# --------------------------------------------------
# Start A2A Server
# --------------------------------------------------
if __name__ == "__main__":
    print("🚀 Starting Email Confirmation Agent on port 8005...")
    
    # Create the server instance
    server = A2AServer(
        port=8005,
        handler=handle_task,
        url="http://localhost:8005"
    )
    
    # Use run_server() to start the server
    run_server(server, host="0.0.0.0", port=8005)