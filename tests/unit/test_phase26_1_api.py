import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_vendor_api_endpoints():
    # 1. Profile Analysis
    res = client.post("/vendor/profile/analyze", json={"name": "Test Wholesaler", "tags": ["wholesale"]})
    assert res.status_code == 200
    assert res.json()["profile"]["type"] == "WHOLESALER"
    
    # 2. Product Classification
    res = client.post("/vendor/product/classify", json={"name": "Cove Light LED", "tags": ["lighting"]})
    assert res.status_code == 200
    assert res.json()["product"]["analysis"]["category"] == "LIGHTING"
    
    # 3. Material Analysis
    res = client.post("/vendor/material/analyze", json={"name": "Granite Slab"})
    assert res.status_code == 200
    assert res.json()["material"]["category"] == "NATURAL_STONE"
    
    # 4. Brand Classification
    res = client.post("/vendor/brand/classify", json={"name": "Kohler Signature"})
    assert res.status_code == 200
    assert res.json()["brand"]["tier"] == "LUXURY"
    
    # 5. Ontology
    res = client.get("/vendor/ontology/categories")
    assert res.status_code == 200
    assert "FLOORING" in res.json()
