import pytest
from src.builder_ai.models.builder_models import (
    SiteActivity, TradeType, ExecutionPhase, MilestoneStatus,
    SurfaceCondition, InstallationEnvironment, InstallationStatus,
    RiskLevel, QualityCheckpoint
)
from src.builder_ai.semantics.installation_engines import (
    InstallationSequencingEngine, ToolRequirementEngine,
    SurfacePreparationValidationEngine, FinishProtectionEngine,
    InstallationRiskEngine, ReworkPreventionEngine,
    QualityCheckpointEngine, InstallationReadinessEngine,
    PostInstallationValidationEngine
)
import uuid

@pytest.fixture
def sample_task():
    return SiteActivity(
        id="T1", name="marble_flooring", trade=TradeType.FLOORING,
        phase=ExecutionPhase.INSTALLATION, duration_days=10,
        labor_required={}
    )

@pytest.fixture
def sample_condition():
    return SurfaceCondition(
        moisture_level=5.0, flatness_mm=1.0, is_dust_free=True,
        is_cured=True, substrate_type="CONCRETE"
    )

@pytest.fixture
def sample_env():
    return InstallationEnvironment(
        temperature_c=25.0, humidity_percent=40.0,
        dust_level="LOW", ventilation_status="GOOD"
    )

def test_installation_sequencing():
    engine = InstallationSequencingEngine()
    steps = engine.sequence_installation("marble_flooring")
    assert len(steps) == 5
    assert steps[0].description == "Surface cleaning"

def test_tool_requirement():
    engine = ToolRequirementEngine()
    steps = [InstallationSequencingEngine().sequence_installation("marble_flooring")[0]]
    # Step 0 requires Broom, Vacuum
    available = ["Broom"]
    status = engine.check_tools(steps, available)
    assert status["has_all"] is False
    assert "Vacuum" in status["missing_tools"]

def test_surface_validation(sample_condition):
    engine = SurfacePreparationValidationEngine()
    # Veneer requires < 12% moisture
    status = engine.validate_surface(sample_condition, "veneer")
    assert status["ready"] is True
    
    sample_condition.moisture_level = 20.0
    status_bad = engine.validate_surface(sample_condition, "veneer")
    assert status_bad["ready"] is False

def test_finish_protection():
    engine = FinishProtectionEngine()
    completed = [SiteActivity(id="C1", name="Floor", trade=TradeType.FLOORING, phase=ExecutionPhase.INSTALLATION, duration_days=1, labor_required={})]
    active = [SiteActivity(id="A1", name="Joinery", trade=TradeType.CARPENTRY, phase=ExecutionPhase.INSTALLATION, duration_days=1, labor_required={})]
    
    recommendations = engine.analyze_protection(completed, active)
    assert len(recommendations) == 1
    assert recommendations[0].protection_type == "PLYWOOD_COVERING"

def test_installation_risk(sample_task, sample_env):
    engine = InstallationRiskEngine()
    sample_task.trade = TradeType.PAINTING
    sample_env.humidity_percent = 85.0
    risks = engine.detect_risks(sample_task, sample_env)
    assert len(risks) == 1
    assert risks[0].type == "ENVIRONMENTAL_CONFLICT"

def test_rework_prevention():
    engine = ReworkPreventionEngine()
    active = SiteActivity(id="T1", name="Painting", trade=TradeType.PAINTING, phase=ExecutionPhase.FINISHING_TOUCHES, duration_days=1, labor_required={})
    nearby = [SiteActivity(id="T2", name="Sanding", trade=TradeType.CARPENTRY, phase=ExecutionPhase.INSTALLATION, duration_days=1, labor_required={})]
    
    alert = engine.prevent_rework(active, nearby)
    assert alert["alert"] is True
    assert "Sanding" in alert["blocking_activities"]

def test_quality_checkpoints():
    engine = QualityCheckpointEngine()
    checkpoints = engine.generate_checkpoints("waterproofing")
    assert len(checkpoints) == 3
    assert any("Pond Test" in c.name for c in checkpoints)

def test_installation_readiness(sample_task, sample_condition):
    engine = InstallationReadinessEngine()
    status = engine.verify_readiness(sample_task, sample_condition, [])
    assert status["status"] == "READY"
    
    sample_condition.is_cured = False
    status_not = engine.verify_readiness(sample_task, sample_condition, [])
    assert status_not["status"] == "NOT_READY"

def test_post_installation_validation(sample_task):
    engine = PostInstallationValidationEngine()
    checkpoints = [
        QualityCheckpoint(id="Q1", name="Check 1", requirement="R1", is_approved=True),
        QualityCheckpoint(id="Q2", name="Check 2", requirement="R2", is_approved=False)
    ]
    val = engine.validate_post_install(sample_task, checkpoints)
    assert val["valid"] is False
    assert val["status"] == InstallationStatus.REWORK_REQUIRED
    
    checkpoints[1].is_approved = True
    val_ok = engine.validate_post_install(sample_task, checkpoints)
    assert val_ok["valid"] is True
    assert val_ok["status"] == InstallationStatus.COMPLETED
