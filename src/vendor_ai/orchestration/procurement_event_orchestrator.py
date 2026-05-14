from typing import List, Dict, Any, Optional
from src.vendor_ai.realtime.inventory_engine import InventoryAwarenessEngine
from src.vendor_ai.realtime.pricing_engine import DynamicPricingEngine
from src.vendor_ai.realtime.delivery_engine import DeliveryStatusEngine
from src.vendor_ai.realtime.recommendation_adaptation_engine import RecommendationAdaptationEngine
from src.vendor_ai.coordination.models.coordination_models import ProcurementEvent, ProcurementEventType, RealTimeTrace
import uuid

class ProcurementEventOrchestrator:
    def __init__(self):
        self.inventory_engine = InventoryAwarenessEngine()
        self.pricing_engine = DynamicPricingEngine()
        self.delivery_engine = DeliveryStatusEngine()
        self.adaptation_engine = RecommendationAdaptationEngine()

    def process_realtime_event(self, session_id: str, event: ProcurementEvent) -> Dict[str, Any]:
        """Orchestrates the response to a real-time procurement event."""
        logic = [f"Processing real-time event: {event.event_type}"]
        reactions = []
        
        if event.event_type == ProcurementEventType.INVENTORY_CHANGE:
            item_id = event.payload.get("item_id")
            stock = event.payload.get("stock_level")
            inv_state = self.inventory_engine.check_inventory(item_id, stock)
            alerts = self.inventory_engine.detect_inventory_risks([inv_state])
            reactions.append({"type": "INVENTORY_STATE", "data": inv_state.model_dump()})
            reactions.extend([{"type": "ALERT", "data": a.model_dump()} for a in alerts])
            
            if inv_state.status == "OUT_OF_STOCK":
                adaptation = self.adaptation_engine.adapt_recommendations(session_id, [{"type": "INVENTORY_CHANGE", "item_id": item_id, "status": "OUT_OF_STOCK"}])
                reactions.append({"type": "ADAPTATION", "data": adaptation})

        elif event.event_type == ProcurementEventType.PRICE_CHANGE:
            item_id = event.payload.get("item_id")
            old_p = event.payload.get("old_price")
            new_p = event.payload.get("new_price")
            p_update = self.pricing_engine.process_price_change(item_id, old_p, new_p)
            alerts = self.pricing_engine.detect_pricing_risks([p_update])
            reactions.append({"type": "PRICING_UPDATE", "data": p_update.model_dump()})
            reactions.extend([{"type": "ALERT", "data": a.model_dump()} for a in alerts])

        trace = RealTimeTrace(
            id=f"RT_ORCH_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            action="REALTIME_ORCHESTRATION",
            logic_chain=logic,
            event_id=event.id
        )
        
        return {
            "event_id": event.id,
            "reactions": reactions,
            "orchestration_trace": trace,
            "status": "SUCCESS"
        }
