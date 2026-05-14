import pytest
from src.vendor_ai.pricing.vendor_pricing_engine import VendorPricingEngine

def test_vendor_pricing():
    engine = VendorPricingEngine()
    product = {"id": "P1", "name": "Marble", "base_price_sqft": 100}
    
    # Manufacturer (1.0x)
    res_m = engine.calculate_vendor_price(product, "MANUFACTURER")
    assert res_m["final_price"] == 100
    
    # Retailer (1.35x)
    res_r = engine.calculate_vendor_price(product, "RETAILER")
    assert res_r["final_price"] == 135
    
    # Imported (1.5x)
    res_i = engine.calculate_vendor_price(product, "IMPORTED_SUPPLIER")
    assert res_i["final_price"] == 150
