import time
import requests

BASE_URL = "http://127.0.0.1:8000"

print("==================================================================")
print(" NEPAL GEA CROSS-AGENCY INTEROPERABILITY & CONSENT GATEWAY DEMO ")
print("==================================================================")

# Step 1: Municipality initiates verification
print("\n[Step 1] Municipality (Ward 04) creates verification request for PAN 300123456...")
req_res = requests.post(f"{BASE_URL}/api/v1/municipality/request-verification", json={
    "pan": "300123456",
    "fiscal_year": "2082/83",
    "purpose": "Business Registration Renewal"
})
req_data = req_res.json()
request_id = req_data["request_id"]
print(f" -> Request ID generated: {request_id}")
print(f" -> Gateway Status: {req_data['status']} (Awaiting citizen consent)")

# Step 2: Querying status before consent
print("\n[Step 2] Municipality checks verification status immediately...")
status_before = requests.get(f"{BASE_URL}/api/v1/municipality/check-status/{request_id}").json()
print(f" -> Current Response: {status_before['message']}")

# Step 3: Citizen provides cryptographic authorization
print("\n[Step 3] Citizen opens Nagarik App and authorizes access...")
time.sleep(1)
consent_res = requests.post(f"{BASE_URL}/api/v1/gateway/consent/action", json={
    "request_id": request_id,
    "action": "APPROVE"
}).json()
print(f" -> Citizen Decision: {consent_res['decision']}")
print(f" -> Generated Audit Hash: {consent_res['audit_hash']}")

# Step 4: Final verification check
print("\n[Step 4] Municipality queries the Gateway once consent is active...")
status_after = requests.get(f"{BASE_URL}/api/v1/municipality/check-status/{request_id}").json()
print(f" -> Interoperability Result: Tax Cleared = {status_after['tax_cleared']}")
print(f" -> Taxpayer Name Verified: {status_after['citizen_name']}")
print("\n[SUCCESS] Cross-agency verification completed with zero physical paper exchange.")
print("==================================================================")