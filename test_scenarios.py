import requests
import json
import time

BASE_URL = "http://localhost:8000/tasks/send"

def send_task(task_id, message_text):
    """Send a task to the Root Orchestrator."""
    payload = {
        "id": task_id,
        "message": {
            "role": "user",
            "parts": [
                {
                    "type": "text",
                    "text": message_text
                }
            ]
        }
    }
    
    print(f"\n{'='*60}")
    print(f"🚀 Sending Task: {task_id}")
    print(f"📝 Message: {message_text}")
    print(f"{'='*60}\n")
    
    try:
        response = requests.post(
            BASE_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=60
        )
        
        if response.status_code == 200:
            print("✅ Response received!\n")
            print(json.dumps(response.json(), indent=2))
            return response.json()
        else:
            print(f"❌ Failed with status: {response.status_code}")
            print(response.text)
            return None
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def scenario_1_full_claim():
    """Test a complete claim process."""
    print("\n" + "="*60)
    print("SCENARIO 1: Complete Insurance Claim Process")
    print("="*60)
    
    send_task(
        "claim-001",
        "I need to file an insurance claim for my damaged vehicle. "
        "I have my license and insurance documents ready."
    )
    

def scenario_2_document_verification_only():
    """Test only document verification."""
    print("\n" + "="*60)
    print("SCENARIO 2: Document Verification Only")
    print("="*60)
    
    response = requests.post(
        "http://localhost:8001/tasks/send",
        json={
            "id": "doc-verify-001",
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": "Verify my documents"}]
            }
        },
        timeout=30
    )
    print(json.dumps(response.json(), indent=2))

def scenario_3_policy_check():
    """Test policy eligibility check."""
    print("\n" + "="*60)
    print("SCENARIO 3: Policy Eligibility Check")
    print("="*60)
    
    response = requests.post(
        "http://localhost:8002/tasks/send",
        json={
            "id": "policy-001",
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": "Check if my policy is valid"}]
            }
        },
        timeout=30
    )
    print(json.dumps(response.json(), indent=2))

def scenario_4_damage_analysis():
    """Test damage analysis."""
    print("\n" + "="*60)
    print("SCENARIO 4: Damage Analysis")
    print("="*60)
    
    response = requests.post(
        "http://localhost:8003/tasks/send",
        json={
            "id": "damage-001",
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": "Analyze vehicle damage from uploaded photo"}]
            }
        },
        timeout=30
    )
    print(json.dumps(response.json(), indent=2))

def scenario_5_stress_test():
    """Send multiple requests to test concurrent handling."""
    print("\n" + "="*60)
    print("SCENARIO 5: Stress Test (3 concurrent claims)")
    print("="*60)
    
    for i in range(3):
        send_task(
            f"stress-test-{i+1}",
            f"Insurance claim #{i+1} - vehicle damage assessment"
        )
        time.sleep(2)  # Small delay between requests

def main():
    """Run all test scenarios."""
    print("\n🧪 A2A Insurance Claim System - Test Suite")
    print("="*60)
    
    scenarios = {
        "1": ("Full Claim Process", scenario_1_full_claim),
        "2": ("Document Verification Only", scenario_2_document_verification_only),
        "3": ("Policy Check Only", scenario_3_policy_check),
        "4": ("Damage Analysis Only", scenario_4_damage_analysis),
        "5": ("Stress Test", scenario_5_stress_test),
        "all": ("Run All Scenarios", None)
    }
    
    print("\nAvailable Test Scenarios:")
    for key, (name, _) in scenarios.items():
        print(f"  {key}. {name}")
    
    choice = input("\nSelect scenario (1-5, all, or q to quit): ").strip().lower()
    
    if choice == "q":
        print("👋 Exiting...")
        return
    elif choice == "all":
        scenario_1_full_claim()
        time.sleep(3)
        scenario_2_document_verification_only()
        time.sleep(3)
        scenario_3_policy_check()
        time.sleep(3)
        scenario_4_damage_analysis()
        time.sleep(3)
        scenario_5_stress_test()
    elif choice in scenarios and choice != "all":
        _, func = scenarios[choice]
        func()
    else:
        print("❌ Invalid choice!")
        return
    
    print("\n✅ Test completed!")

if __name__ == "__main__":
    main()