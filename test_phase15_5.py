import os
import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.knowledge.validation.engine.conflict_detector import ConflictDetector
from src.knowledge.validation.engine.jurisdiction_resolver import JurisdictionResolver
from src.knowledge.validation.engine.duplicate_detector import DuplicateDetector
from src.knowledge.validation.engine.source_verifier import SourceVerifier
from src.knowledge.memory.models.memory_model import MemoryModel

client = TestClient(app)

@pytest.fixture
def mock_rules():
    return [
        {
            "rule_id": "RULE_1",
            "jurisdiction": "NBC",
            "subcategory": "corridor",
            "constraints": {"min_width": 1200}
        },
        {
            "rule_id": "RULE_2",
            "jurisdiction": "LOCAL",
            "subcategory": "corridor",
            "constraints": {"min_width": 1000}
        }
    ]

def test_jurisdiction_resolution():
    """Verify that LOCAL overrides NBC."""
    winner = JurisdictionResolver.resolve_winner("LOCAL", "NBC")
    assert winner == 1
    
    winner = JurisdictionResolver.resolve_winner("NBC", "LOCAL")
    assert winner == 2
    
    winner = JurisdictionResolver.resolve_winner("UDCPR", "NBC")
    assert winner == 1

def test_conflict_detection(mock_rules):
    """Verify that contradictory rules are detected."""
    detector = ConflictDetector(mock_rules)
    conflicts = detector.detect_conflicts()
    
    assert len(conflicts) > 0
    conflict = conflicts[0]
    assert conflict.rule_a == "RULE_1"
    assert conflict.rule_b == "RULE_2"
    assert conflict.winner == "RULE_2" # LOCAL wins

def test_duplicate_detection():
    """Verify that duplicate entries are detected."""
    entries = [
        MemoryModel(memory_id="1", knowledge_type="RULE", source="S", version="1", checksum="AAA"),
        MemoryModel(memory_id="2", knowledge_type="RULE", source="S", version="1", checksum="AAA")
    ]
    detector = DuplicateDetector(entries)
    issues = detector.detect_duplicates()
    
    assert len(issues) > 0
    assert any(i.issue_type == "DUPLICATE" for i in issues)

def test_source_verification():
    """Verify that missing sources are flagged."""
    entries = [
        MemoryModel(memory_id="1", knowledge_type="RULE", source="unknown", version="1", checksum="A"),
        MemoryModel(memory_id="2", knowledge_type="RULE", source="S", version="", checksum="B")
    ]
    verifier = SourceVerifier(entries)
    issues = verifier.verify_sources()
    
    assert len(issues) >= 2
    assert any(i.issue_type == "SOURCE_MISSING" for i in issues)
    assert any(i.issue_type == "VERSION_MISSING" for i in issues)

def test_validation_api():
    """Verify that validation endpoints work."""
    # Ensure memory is synced first
    client.post("/memory/sync")
    
    response = client.get("/knowledge/validate")
    assert response.status_code == 200
    assert "report" in response.json()
    
    response = client.get("/knowledge/integrity")
    assert response.status_code == 200
    assert "integrity_score" in response.json()

def test_system_stability():
    """Confirm existing systems are unaffected."""
    assert client.get("/memory/status").status_code == 200
    assert client.get("/graph/nodes").status_code == 200
    assert client.get("/knowledge/rules").status_code == 200
