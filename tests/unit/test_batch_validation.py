import pytest
from src.core.project.context import ProjectContext
from src.core.project.batch_validator import BatchValidator
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.agent_registry import registry
from src.domains.architecture.agent import ArchitectureDomainAgent
from fastapi.testclient import TestClient
from src.api.main import app

@pytest.fixture
def setup_batch():
    registry.register("architecture", ArchitectureDomainAgent())
    orchestrator = Orchestrator()
    return BatchValidator(orchestrator)

def test_batch_validation_logic(setup_batch):
    validator = setup_batch
    context = ProjectContext(
        project_name="Test Project",
        building_type="residential",
        jurisdiction="NBC",
        occupancy=50
    )
    
    items = [
        "corridor width 1000mm",
        "staircase width 1200mm"
    ]
    
    results = validator.validate_project(context, items)
    
    assert len(results) == 2
    assert results[0].verdict == "PASS"
    assert results[1].verdict == "PASS"
    assert results[0].version == "NBC"

def test_batch_validation_api():
    client = TestClient(app)
    payload = {
        "context": {
            "project_name": "API Batch Test",
            "building_type": "residential",
            "jurisdiction": "NBC",
            "occupancy": 50
        },
        "items": [
            "corridor width 800mm",
            "staircase width 1200mm"
        ]
    }
    
    response = client.post("/project/validate", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    assert data["project_name"] == "API Batch Test"
    assert len(data["results"]) == 2
    
    # 800mm < 900mm (NBC) -> FAIL
    assert data["results"][0]["verdict"] == "FAIL"
    assert data["results"][1]["verdict"] == "PASS"
