from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import ProcurementStage

class DeliveryStatusEngine:
    def track_status(self, item_id: str, current_stage: ProcurementStage) -> Dict[str, Any]:
        """Tracks delivery milestones and estimates progress."""
        progress_map = {
            ProcurementStage.SPECIFICATION: 0,
            ProcurementStage.QUOTATION: 10,
            ProcurementStage.ORDER_PLACED: 20,
            ProcurementStage.MANUFACTURING: 40,
            ProcurementStage.QUALITY_CHECK: 60,
            ProcurementStage.DISPATCHED: 70,
            ProcurementStage.IN_TRANSIT: 85,
            ProcurementStage.SITE_RECEIVED: 95,
            ProcurementStage.INSTALLATION: 98,
            ProcurementStage.COMPLETED: 100
        }
        
        return {
            "item_id": item_id,
            "stage": current_stage,
            "progress_percentage": progress_map.get(current_stage, 0),
            "is_delayed": False # Mock for now
        }
