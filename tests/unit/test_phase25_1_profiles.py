import pytest
from src.client_ai.semantics.client_classifier import ClientClassifier
from src.client_ai.models.client_models import ClientCategory, AgeGroup, RelationshipType

@pytest.fixture
def classifier():
    return ClientClassifier()

def test_single_client_classification(classifier):
    data = {
        "client_id": "c1",
        "family": {
            "members": [{"id": "m1", "age_group": "ADULT", "relationship": "OTHER"}]
        }
    }
    profile = classifier.classify(data)
    assert profile.category == ClientCategory.SINGLE
    assert profile.family.total_count == 1

def test_nuclear_family_classification(classifier):
    data = {
        "client_id": "c2",
        "family": {
            "members": [
                {"id": "m1", "age_group": "ADULT", "relationship": "SPOUSE"},
                {"id": "m2", "age_group": "ADULT", "relationship": "SPOUSE"},
                {"id": "m3", "age_group": "KID", "relationship": "CHILD"}
            ]
        }
    }
    profile = classifier.classify(data)
    assert profile.category == ClientCategory.NUCLEAR_FAMILY
    assert profile.family.has_kids is True

def test_joint_family_classification(classifier):
    data = {
        "client_id": "c3",
        "family": {
            "members": [
                {"id": "m1", "age_group": "ELDERLY", "relationship": "PARENT"},
                {"id": "m2", "age_group": "ADULT", "relationship": "SPOUSE"},
                {"id": "m3", "age_group": "KID", "relationship": "CHILD"},
                {"id": "m4", "age_group": "ADULT", "relationship": "SIBLING"},
                {"id": "m5", "age_group": "ADULT", "relationship": "SPOUSE"}
            ]
        }
    }
    profile = classifier.classify(data)
    assert profile.category == ClientCategory.JOINT_FAMILY
    assert profile.family.is_multi_generational is True

def test_explicit_luxury_classification(classifier):
    data = {
        "client_id": "c4",
        "category": "LUXURY_CLIENT",
        "family": {"members": []}
    }
    profile = classifier.classify(data)
    assert profile.category == ClientCategory.LUXURY_CLIENT
