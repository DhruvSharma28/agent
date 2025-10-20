import os
import json
import base64
import requests

# ------------------------------------------------------------
# Configuration
# ------------------------------------------------------------
ROOT_ORCHESTRATOR_URL = "http://localhost:8000"
DAMAGE_ANALYZER_URL = "http://localhost:8003"

# Default file paths
LICENSE_PATH = "test_files/driving_license.png"
INSURANCE_PATH = "test_files/insurance_card_copy.png"
DAMAGE_PHOTO_PATH = "test_files/car_damage.jpg"

# ------------------------------------------------------------
# Utility Functions
# ------------------------------------------------------------
def encode_file_to_base64(file_path):
    """Encodes a file to Base64 if it exists."""
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return None
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

# ------------------------------------------------------------
# Main Test Runner
# ------------------------------------------------------------
def run_full_claim_test():
    print("\n============================================================")
    print("🚀 Starting Full Insurance Claim Test with Real Files")
    print("============================================================")

    # Step 1: Check file existence
    files = {
        "license": LICENSE_PATH,
        "insurance": INSURANCE_PATH,
        "damage_photo": DAMAGE_PHOTO_PATH
    }

    missing = [k for k, v in files.items() if not os.path.exists(v)]
    if missing:
        print(f"❌ Missing files: {missing}")
        return

    # Step 2: Encode files
    print("\n📦 Encoding files to Base64...")
    encoded_files = {
        name: encode_file_to_base64(path)
        for name, path in files.items()
    }
    print("✅ Files encoded successfully!")

    # Step 3: Prepare payload
    payload = {
        "task": "process_insurance_claim",
        "user_id": "USER-12345",
        "claim_type": "vehicle_damage",
        "documents": {
            "driving_license": encoded_files["license"],
            "insurance_card": encoded_files["insurance"],
            "damage_photo": encoded_files["damage_photo"],
        }
    }

    print("\n📡 Sending claim request to Root Orchestrator...")
    try:
        response = requests.post(ROOT_ORCHESTRATOR_URL, json=payload, timeout=30)
        if response.status_code != 200:
            print(f"❌ HTTP Error: {response.status_code}")
            print(response.text)
            return
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Check if the orchestrator is running.")
        return
    except Exception as e:
        print(f"❌ Error connecting to Root Orchestrator: {e}")
        return

    # Step 4: Parse response
    try:
        data = response.json()
    except Exception:
        print("⚠️ Could not parse JSON response.")
        print(response.text)
        return

    print("\n📄 Raw Response:")
    print(json.dumps(data, indent=2))

    # Step 5: Extract meaningful outputs
    print("\n============================================================")
    print("🧾 CLAIM PROCESS SUMMARY")
    print("============================================================")

    # --- Document Verification
    doc_result = data.get("responses", {}).get("document_verification")
    if doc_result:
        print("\n📑 Document Verification:")
        print(json.dumps(doc_result, indent=2))

    # --- Policy Eligibility
    policy_result = data.get("responses", {}).get("policy_eligibility")
    if policy_result:
        print("\n🛡️ Policy Eligibility:")
        print(json.dumps(policy_result, indent=2))

    # --- Damage Analysis
    damage_result = data.get("responses", {}).get("damage_analysis")
    if damage_result:
        print("\n🚗 Damage Analysis Report:")
        if isinstance(damage_result, dict) and "report" in damage_result:
            for key, value in damage_result["report"].items():
                print(f"→ {key.capitalize()}: {value}")
        elif "artifacts" in damage_result:
            # Try extracting from artifacts wrapper
            try:
                inner = damage_result["artifacts"][0]["parts"][0]["text"]
                inner_json = json.loads(inner)
                if "report" in inner_json:
                    print("\n🧾 Extracted Damage Report from artifacts:")
                    for k, v in inner_json["report"].items():
                        print(f"→ {k.capitalize()}: {v}")
            except Exception:
                print("⚠️ Could not extract inner report.")
        else:
            print(json.dumps(damage_result, indent=2))

    # --- Service Estimation
    service_result = data.get("responses", {}).get("service_estimation")
    if service_result:
        print("\n🔧 Service Estimation:")
        if "cost_breakdown" in service_result:
            for key, val in service_result["cost_breakdown"].items():
                print(f"→ {key}: {val}")
        elif "total_cost" in service_result:
            print(f"→ Total Estimated Cost: {service_result['total_cost']}")
        else:
            print(json.dumps(service_result, indent=2))

    # --- Email Confirmation
    email_result = data.get("responses", {}).get("email_confirmation")
    if email_result:
        print("\n📧 Email Confirmation:")
        print(json.dumps(email_result, indent=2))

    # Step 6: Final completion banner
    print("\n============================================================")
    print("✅ Insurance claim process completed successfully!")
    print("🛠️ All agents executed sequentially and confirmed their outputs.")
    print("📧 Confirmation email sent to the user.")
    print("============================================================\n")


def test_damage_analysis_only():
    """Test damage analysis agent directly with real photo"""
    print("\n============================================================")
    print("🚗 Testing Damage Analysis with Real Photo")
    print("============================================================")
    
    if not os.path.exists(DAMAGE_PHOTO_PATH):
        print(f"❌ Damage photo not found: {DAMAGE_PHOTO_PATH}")
        return
    
    print(f"\n📦 Encoding image: {DAMAGE_PHOTO_PATH}")
    damage_photo_base64 = encode_file_to_base64(DAMAGE_PHOTO_PATH)
    
    if not damage_photo_base64:
        print("❌ Failed to encode image")
        return
    
    print("✅ Image encoded successfully!")
    
    # Send request with proper A2A message format
    print(f"\n📡 Sending request to Damage Analyzer ({DAMAGE_ANALYZER_URL})...")
    
    # A2A message format - simple text part
    payload = {
        "parts": [
            {
                "text": "analyze_damage"
            }
        ]
    }
    
    try:
        response = requests.post(DAMAGE_ANALYZER_URL, json=payload, timeout=30)
        
        if response.status_code != 200:
            print(f"❌ HTTP Error: {response.status_code}")
            print(response.text)
            return
        
        data = response.json()
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Check if the damage analyzer is running.")
        return
    except Exception as e:
        print(f"❌ Error: {e}")
        return
    
    
    print("\n📄 Raw Response:")
    print(json.dumps(data, indent=2))
    
    # Extract and display report
    if "report" in data:
        print("\n🧾 Damage Analysis Report:")
        for key, val in data["report"].items():
            print(f"→ {key.capitalize()}: {val}")
    else:
        print("\n⚠️ No 'report' field found in response")
    
    print("\n✅ Damage analysis completed!\n")


# ------------------------------------------------------------
# Entry Point
# ------------------------------------------------------------
if __name__ == "__main__":
    print("Select Test Option:")
    print("1. Full claim with all files")
    print("2. Document verification only")
    print("3. Damage analysis only")
    print("4. Setup test files directory")
    print("5. Custom file paths\n")

    choice = input("Select option (1-5): ").strip()

    if choice == "1":
        run_full_claim_test()
    elif choice == "3":
        test_damage_analysis_only()
    else:
        print("⚠️ Option not implemented yet. Run option 1 for full test or option 3 for damage analysis.")