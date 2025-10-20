@echo off
echo 🚀 Starting the Insurance Claim A2A Agentic System...
echo ================================================

rem --- LANGCHAIN AGENTS ---
echo 🧭 Starting Root Orchestrator Agent (LangChain)...
start cmd /k "python langchain_agents\\root_orchestrator\\agent.py"

echo 📋 Starting Policy Eligibility Agent (LangChain)...
start cmd /k "python langchain_agents\\policy_eligibility_agent\\agent.py"

echo 📧 Starting Email Confirmation Agent (LangChain)...
start cmd /k "python langchain_agents\\email_confirmation_agent\\agent.py"

rem --- ADK AGENTS ---
echo 📄 Starting Document Verification Agent (ADK)...
start cmd /k "python adk_agents\\document_verification_agent\\agent.py"

echo 🚗 Starting Damage Analyzer Agent (ADK)...
start cmd /k "python adk_agents\\damage_analyzer_agent\\agent.py"

echo 🛠️  Starting Service Estimator Agent (ADK)...
start cmd /k "python adk_agents\\service_estimator_agent\\agent.py"

echo ✅ All agents launched successfully!
pause
