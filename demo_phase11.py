import os
import requests
import json
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

print("=== PHASE 11: PROFESSIONAL PDF REPORT DEMO ===")

payload = {
    "context": {
        "project_name": "Emerald Heights",
        "building_type": "residential",
        "jurisdiction": "NBC",
        "occupancy": 150
    },
    "items": [
        "corridor width 850mm",
        "staircase width 1300mm",
        "corridor width 1200mm"
    ]
}

print(f"\nGenerating report for project: {payload['context']['project_name']}")

# We use the TestClient to call the API endpoint
response = client.post("/project/report", json=payload)

if response.status_code == 200:
    # Get filename from headers if possible, or use a default
    content_disposition = response.headers.get("content-disposition")
    if content_disposition:
        filename = content_disposition.split("filename=")[1].strip('"')
    else:
        filename = "Emerald_Heights_Report.pdf"
    
    # Save the PDF
    output_path = os.path.join("reports", filename)
    if not os.path.exists("reports"):
        os.makedirs("reports")
        
    with open(output_path, "wb") as f:
        f.write(response.content)
        
    print(f"\nSUCCESS: PDF Report generated successfully!")
    print(f"Report saved to: {os.path.abspath(output_path)}")
    print("\nSections included in PDF:")
    print("- Professional Header (Project Details)")
    print("- Validation Summary Table (Color-coded PASS/FAIL)")
    print("- Detailed Explanations & Recommendations")
    print("- Official Citations (NBC 2016)")
    print("- Footer with Timestamp & Version")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
