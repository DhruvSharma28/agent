#!/bin/bash

echo "🚀 Starting the Insurance Claim A2A Agentic System..."
echo "====================================================="
sleep 1

# --- LANGCHAIN AGENTS ---
echo "🧭 Starting Root Orchestrator Agent (LangChain)..."
gnome-terminal -- bash -c "python3 langchain_agents/root_orchestrator/agent.py; exec bash"

echo "📋 Starting Policy Eligibility Agent (LangChain)..."
gnome-terminal -- bash -c "python3 langchain_agents/policy_eligibility_agent/agent.py; exec bash"

echo "📧 Starting Email Confirmation Agent (LangChain)..."
gnome-terminal -- bash -c "python3 langchain_agents/email_confirmation_agent/agent.py; exec bash"

# --- ADK AGENTS ---
echo "📄 Starting Document Verification Agent (ADK)..."
gnome-terminal -- bash -c "python3 adk_agents/document_verification_agent/agent.py; exec bash"

echo "🚗 Starting Damage Analyzer Agent (ADK)..."
gnome-terminal -- bash -c "python3 adk_agents/damage_analyzer_agent/agent.py; exec bash"

echo "🛠️  Starting Service Estimator Agent (ADK)..."
gnome-terminal -- bash -c "python3 adk_agents/service_estimator_agent/agent.py; exec bash"

echo "✅ All agents launched successfully!"
echo "===================================="
