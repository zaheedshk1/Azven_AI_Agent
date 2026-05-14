import pytest
from src.builder_ai.models.builder_models import (
    SiteDelivery, UnloadingSlot, StagingZone, SiteInventory,
    MaterialConsumption, LogisticsRisk, DeliveryStatus, 
    RiskLevel, MilestoneStatus, SiteActivity, ExecutionPhase, TradeType
)
from src.builder_ai.semantics.logistics_engines import (
    DeliverySchedulingEngine, MaterialStagingEngine, 
    InstallationReadinessEngine, StorageZoneEngine,
    MaterialConsumptionForecastEngine, DeliveryRiskPropagationEngine,
    UnloadingCoordinationEngine
)
import uuid

@pytest.fixture
def sample_deliveries():
    return [
        SiteDelivery(
            id="D1", material_name="Marble", quantity=100.0, unit="sqm",
            estimated_arrival="2026-06-01T10:00:00", vendor_id="V1",
            status=DeliveryStatus.SCHEDULED
        ),
        SiteDelivery(
            id="D2", material_name="Cement", quantity=50.0, unit="bags",
            estimated_arrival="2026-06-02T09:00:00", vendor_id="V2",
            status=DeliveryStatus.DELAYED
        )
    ]

@pytest.fixture
def sample_zones():
    return [
        StagingZone(
            id="Z1", name="Heavy Material Zone", max_capacity=500.0,
            current_load=100.0, supported_materials=["Marble", "Cement"]
        ),
        StagingZone(
            id="Z2", name="Climate Controlled", max_capacity=100.0,
            current_load=10.0, supported_materials=["Paint"]
        )
    ]

def test_delivery_scheduling():
    engine = DeliverySchedulingEngine()
    delivery = SiteDelivery(
        id="D1", material_name="M1", quantity=10.0, unit="U",
        estimated_arrival="2026-06-01", vendor_id="V1"
    )
    scheduled = engine.schedule_delivery(delivery, "2026-06-05")
    assert scheduled.estimated_arrival == "2026-06-05"

def test_material_staging(sample_zones):
    engine = MaterialStagingEngine()
    zone_id = engine.analyze_staging("Marble", 50.0, sample_zones)
    assert zone_id == "Z1"
    
    # Test capacity overflow
    zone_id_full = engine.analyze_staging("Marble", 1000.0, sample_zones)
    assert zone_id_full is None

def test_installation_readiness():
    engine = InstallationReadinessEngine()
    task = SiteActivity(
        id="T1", name="Marble", trade=TradeType.FLOORING,
        phase=ExecutionPhase.INSTALLATION, duration_days=5,
        labor_required={}
    )
    inventory = [
        SiteInventory(
            material_id="Marble", on_site_quantity=100.0,
            staged_quantity=100.0, installed_quantity=0.0, location_id="Z1"
        )
    ]
    readiness = engine.verify_readiness(task, inventory)
    assert readiness["overall_ready"] is True

def test_storage_analysis(sample_zones):
    engine = StorageZoneEngine()
    analysis = engine.analyze_storage(sample_zones)
    assert analysis["total_capacity"] == 600.0
    assert analysis["current_load"] == 110.0

def test_consumption_forecast():
    engine = MaterialConsumptionForecastEngine()
    task = SiteActivity(
        id="T1", name="Marble", trade=TradeType.FLOORING,
        phase=ExecutionPhase.INSTALLATION, duration_days=10,
        labor_required={}
    )
    forecast = engine.forecast_consumption("Marble", [task])
    assert forecast.material_id == "Marble"
    assert forecast.shortage_risk is True

def test_delivery_risk_propagation(sample_deliveries):
    engine = DeliveryRiskPropagationEngine()
    task = SiteActivity(
        id="T1", name="Cement", trade=TradeType.CIVIL,
        phase=ExecutionPhase.STRUCTURAL, duration_days=5,
        labor_required={}
    )
    # D2 is DELAYED
    risks = engine.propagate_risks(sample_deliveries[1], [task])
    assert len(risks) == 1
    assert risks[0].risk_type == "DELIVERY_DELAY"
    assert "T1" in risks[0].impact_tasks

def test_unloading_coordination():
    engine = UnloadingCoordinationEngine()
    slots = [
        UnloadingSlot(id="S1", start_time="10:00", end_time="11:00", capacity_level=0.9),
        UnloadingSlot(id="S2", start_time="11:00", end_time="12:00", capacity_level=0.5)
    ]
    slot_id = engine.coordinate_unloading("D1", slots)
    assert slot_id == "S2"
