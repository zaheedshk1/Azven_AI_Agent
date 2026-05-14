import pytest
from src.interior_ai.services.furniture_intelligence_service import FurnitureIntelligenceService

def test_full_layout_analysis():
    service = FurnitureIntelligenceService()
    items_data = [
        {
            "item_id": "BED1",
            "type": "KING_BED",
            "position": [2500, 2500, 0]
        },
        {
            "item_id": "TAB1",
            "type": "SIDE_TABLE",
            "position": [2600, 2500, 0] # Collision
        }
    ]
    room_geo = {"bounds": [0, 0, 5000, 5000]}
    
    result = service.analyze_layout("S1", items_data, room_geo)
    assert result["session_id"] == "S1"
    assert "validation" in result
    assert len(result["validation"]["violations"]) > 0
    assert result["overall_score"] < 100
