from typing import List, Dict, Any, Optional
from src.vendor_ai.orchestration.procurement_event_orchestrator import ProcurementEventOrchestrator
from src.vendor_ai.coordination.models.coordination_models import ProcurementEvent, ProcurementEventType
import uuid

class RealTimeProcurementService:
    def __init__(self):
        self.orchestrator = ProcurementEventOrchestrator()

    def handle_event(self, session_id: str, event_data: Dict[str, Any]) -> Dict[str, Any]:
        event = ProcurementEvent(
            id=f"EVT_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            event_type=ProcurementEventType(event_data.get("type")),
            payload=event_data.get("payload", {})
        )
        return self.orchestrator.process_realtime_event(session_id, event)

    def trigger_inventory_update(self, session_id: str, item_id: str, stock: int) -> Dict[str, Any]:
        return self.handle_event(session_id, {
            "type": "INVENTORY_CHANGE",
            "payload": {"item_id": item_id, "stock_level": stock}
        })

    def trigger_pricing_update(self, session_id: str, item_id: str, old_price: float, new_price: float) -> Dict[str, Any]:
        return self.handle_event(session_id, {
            "type": "PRICE_CHANGE",
            "payload": {"item_id": item_id, "old_price": old_price, "new_price": new_price}
        })
