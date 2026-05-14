import pytest
from src.client_ai.semantics.activity_mapping_engine import ActivityMappingEngine
from src.client_ai.models.client_models import ClientProfile, ClientCategory, FamilyStructure, LifestyleType, PrivacyLevel

@pytest.fixture
def activity_engine():
    return ActivityMappingEngine()

@pytest.fixture
def mock_profile():
    return ClientProfile(
        client_id="p1",
        category=ClientCategory.NUCLEAR_FAMILY,
        family=FamilyStructure(members=[], total_count=3, has_kids=True),
        lifestyle=[LifestyleType.PRODUCTIVITY],
        privacy_preference=PrivacyLevel.MODERATE
    )

def test_activity_mapping_basic(activity_engine, mock_profile):
    routines = [{"type": "COOKING", "intensity": 0.9}]
    result = activity_engine.map_activities(mock_profile, routines)
    
    assert "COOKING_INTENSIVE" in result["activities"]
    assert "KIDS_PLAY" in result["activities"]
    assert "REMOTE_WORK" in result["activities"]
    assert "Large Modular Kitchen" in result["spatial_requirements"]

def test_activity_mapping_luxury(activity_engine):
    luxury_profile = ClientProfile(
        client_id="p2",
        category=ClientCategory.LUXURY_CLIENT,
        family=FamilyStructure(members=[], total_count=2),
        lifestyle=[LifestyleType.LUXURY],
        privacy_preference=PrivacyLevel.HIGH
    )
    result = activity_engine.map_activities(luxury_profile, [])
    
    assert "SOCIAL_GATHERING" in result["activities"]
    assert "WELLNESS_ROUTINE" in result["activities"]
    assert "Home Theatre" in result["spatial_requirements"] or "Yoga Space" in result["spatial_requirements"]
