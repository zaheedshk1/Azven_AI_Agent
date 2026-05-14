import pytest
from src.interior_ai.visualization.luxury_scoring_engine import LuxuryScoringEngine

def test_luxury_scoring():
    engine = LuxuryScoringEngine()
    elements = [
        {"material": "Marble", "category": "FLOORING"},
        {"type": "CHANDELIER", "category": "LIGHTING"},
        {"material": "Brass", "category": "ACCENT"}
    ]
    report = engine.evaluate_luxury(elements, "LUXURY")
    assert report.overall_luxury_tier in ["PREMIUM", "ULTRA_LUXURY"]
    assert len(report.findings) >= 2
    assert report.lighting_richness > 0.6
