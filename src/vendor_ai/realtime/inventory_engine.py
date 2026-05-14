from typing import List, Dict, Any, Optional
from src.vendor_ai.coordination.models.coordination_models import InventoryState, RealTimeAlert
import uuid

class InventoryAwarenessEngine:
    def check_inventory(self, item_id: str, stock_level: int) -> InventoryState:
        """Analyzes stock levels and determines status."""
        status = "AVAILABLE"
        if stock_level == 0:
            status = "OUT_OF_STOCK"
        elif stock_level < 5:
            status = "LOW_STOCK"
            
        return InventoryState(
            item_id=item_id,
            stock_level=stock_level,
            status=status
        )

    def detect_inventory_risks(self, inventory_states: List[InventoryState]) -> List[RealTimeAlert]:
        """Detects risks like stock depletion and generates alerts."""
        alerts = []
        for state in inventory_states:
            if state.status == "OUT_OF_STOCK":
                alerts.append(RealTimeAlert(
                    id=f"ALT_{uuid.uuid4().hex[:6]}",
                    severity="CRITICAL",
                    alert_type="STOCK_DEPLETION",
                    message=f"Item {state.item_id} is OUT OF STOCK. Immediate substitution required.",
                    impacted_items=[state.item_id]
                ))
            elif state.status == "LOW_STOCK":
                alerts.append(RealTimeAlert(
                    id=f"ALT_{uuid.uuid4().hex[:6]}",
                    severity="MEDIUM",
                    alert_type="LOW_STOCK_WARNING",
                    message=f"Item {state.item_id} has low stock ({state.stock_level}). Reserve now.",
                    impacted_items=[state.item_id]
                ))
        return alerts
