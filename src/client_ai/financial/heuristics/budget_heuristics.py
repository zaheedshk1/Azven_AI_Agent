from typing import Dict, Any

BUDGET_TIERS = {
    "ECONOMY": {"min": 0, "max": 1500, "label": "Economy"},
    "MID_RANGE": {"min": 1500, "max": 3000, "label": "Mid-range"},
    "PREMIUM": {"min": 3000, "max": 6000, "label": "Premium"},
    "LUXURY": {"min": 6000, "max": 15000, "label": "Luxury"},
    "ULTRA_LUXURY": {"min": 15000, "max": float('inf'), "label": "Ultra Luxury"}
}

# Cost per sqft (example)
UNIT_COSTS = {
    "ECONOMY": 1200,
    "MID_RANGE": 2500,
    "PREMIUM": 4500,
    "LUXURY": 8000,
    "ULTRA_LUXURY": 15000
}

MATERIAL_LUXURY_SCORES = {
    "Italian Marble": 0.95,
    "Engineered Wood": 0.6,
    "Vitrified Tiles": 0.3,
    "Solid Teak": 0.9,
    "Laminate": 0.2,
    "Veneer": 0.7,
    "Imported Hardware": 0.85,
    "Local Hardware": 0.3
}
