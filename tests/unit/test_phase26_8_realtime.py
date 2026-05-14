import pytest
from src.vendor_ai.realtime.inventory_engine import InventoryAwarenessEngine
from src.vendor_ai.realtime.pricing_engine import DynamicPricingEngine
from src.vendor_ai.realtime.delivery_engine import DeliveryStatusEngine
from src.vendor_ai.realtime.recommendation_adaptation_engine import RecommendationAdaptationEngine
from src.vendor_ai.orchestration.procurement_event_orchestrator import ProcurementEventOrchestrator
from src.vendor_ai.coordination.models.coordination_models import ProcurementEvent, ProcurementEventType
from src.vendor_ai.models.vendor_models import ProcurementStage

def test_inventory_awareness():
    engine = InventoryAwarenessEngine()
    # Case: Low stock
    state = engine.check_inventory("I1", 3)
    assert state.status == "LOW_STOCK"
    alerts = engine.detect_inventory_risks([state])
    assert len(alerts) == 1
    assert alerts[0].alert_type == "LOW_STOCK_WARNING"
    
    # Case: Out of stock
    state_out = engine.check_inventory("I2", 0)
    assert state_out.status == "OUT_OF_STOCK"
    alerts_out = engine.detect_inventory_risks([state_out])
    assert alerts_out[0].severity == "CRITICAL"

def test_dynamic_pricing():
    engine = DynamicPricingEngine()
    update = engine.process_price_change("I1", 100.0, 120.0)
    assert update.fluctuation_percentage == 20.0
    alerts = engine.detect_pricing_risks([update])
    assert len(alerts) == 1
    assert alerts[0].alert_type == "PRICE_SPIKE"

def test_delivery_status_tracking():
    engine = DeliveryStatusEngine()
    status = engine.track_status("I1", ProcurementStage.DISPATCHED)
    assert status["progress_percentage"] == 70
    assert status["stage"] == ProcurementStage.DISPATCHED

def test_recommendation_adaptation():
    engine = RecommendationAdaptationEngine()
    events = [{"type": "INVENTORY_CHANGE", "item_id": "I1", "status": "OUT_OF_STOCK"}]
    result = engine.adapt_recommendations("sess1", events)
    assert len(result["adaptations"]) == 1
    assert result["adaptations"][0]["action"] == "SUBSTITUTE"

def test_realtime_orchestration():
    orchestrator = ProcurementEventOrchestrator()
    event = ProcurementEvent(
        id="E1",
        session_id="S1",
        event_type=ProcurementEventType.INVENTORY_CHANGE,
        payload={"item_id": "I1", "stock_level": 0}
    )
    result = orchestrator.process_realtime_event("S1", event)
    assert result["status"] == "SUCCESS"
    # Should have inventory state, alert, and adaptation reactions
    assert len(result["reactions"]) >= 3
    assert any(r["type"] == "ADAPTATION" for r in result["reactions"])
