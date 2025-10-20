from google.adk.agents import Agent
from google.adk.tools.tool_context import ToolContext
from python_a2a import A2AServer,run_server

# ----------------------------------------------------
# Tool: Estimate Service Cost
# ----------------------------------------------------
def estimate_service_cost(damage_level: str, tool_context: ToolContext = None) -> dict:
    """Estimate vehicle repair cost in SGD based on the damage level."""
    try:
        level = damage_level.lower()
        if level == "minor":
            total = 2500
        elif level == "moderate":
            total = 10000
        elif level == "major":
            total = 30000
        else:
            return {"status": "error", "error_message": "Invalid damage level provided."}

        breakdown = {
            "Parts Replacement": round(total * 0.5, 2),
            "Paintwork": round(total * 0.2, 2),
            "Labor": round(total * 0.3, 2),
            "Total": total,
        }
        return {
            "status": "success",
            "cost_breakdown": breakdown,
            "total_cost": f"SGD {total}"
        }

    except Exception as e:
        return {"status": "error", "error_message": str(e)}


# ----------------------------------------------------
# ADK Agent Definition
# ----------------------------------------------------
service_estimator_agent = Agent(
    name="ServiceEstimatorAgent",
    model="gemini-2.5-flash",
    description="Estimates repair cost based on vehicle damage level.",
    instruction=(
        "You are a service cost estimator for vehicle insurance claims.\n"
        "Based on the damage summary provided by the DamageAnalyzerAgent, "
        "prepare a detailed repair cost estimate in SGD.\n"
        "Break down the cost into components such as parts, paintwork, and labor, "
        "then show a total at the end.\n\n"
        "End with: 'Now I will proceed to send a confirmation message.'\n"
        "Then transfer to EmailConfirmationAgent."
    ),
    tools=[estimate_service_cost],
)


# ----------------------------------------------------
# A2A Task Handler
# ----------------------------------------------------
def handle_task(request):
    """Handles A2A task for service cost estimation."""
    print("🛠️ [Service Estimator Agent] Received request:", request)
    print("💰 Estimating repair cost based on damage level...")

    damage_level = request.get("damage_level", "moderate")
    result = estimate_service_cost(damage_level)

    if result["status"] == "success":
        print("\n🔧 Repair Cost Breakdown:")
        for item, value in result["cost_breakdown"].items():
            print(f"  • {item}: SGD {value}")
        print(f"  → Total: {result['total_cost']}")
    else:
        print("⚠️ Error:", result["error_message"])

    print("\n✅ Cost estimation complete. Transferring to EmailConfirmationAgent.")
    return {
        "status": "success",
        "data": result,
        "next_agent": "EmailConfirmationAgent",
        "message": "Repair cost estimated successfully."
    }


# ----------------------------------------------------
# Start A2A Server (python-a2a v0.5.10)
# ----------------------------------------------------
if __name__ == "__main__":
    print("🚀 Starting Service Estimator Agent on port 8004...")
    server = A2AServer(
        port=8004,
        handler=handle_task,
        url="http://localhost:8004"   # ✅ required for agent-card
    )

    run_server(server, host="0.0.0.0", port=8004)
