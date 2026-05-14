from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import RealTimeTrace
import uuid

class RecommendationAdaptationEngine:
    def adapt_recommendations(self, session_id: str, events: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Adapts product recommendations based on real-time events."""
        logic = ["Initiating recommendation adaptation cycle."]
        adaptations = []
        
        for event in events:
            e_type = event.get("type")
            if e_type == "INVENTORY_CHANGE" and event.get("status") == "OUT_OF_STOCK":
                item_id = event.get("item_id")
                adaptations.append({
                    "original_item_id": item_id,
                    "action": "SUBSTITUTE",
                    "reason": "Product out of stock"
                })
                logic.append(f"Detected OUT_OF_STOCK for {item_id}. Triggering substitution logic.")
            
            elif e_type == "PRICE_CHANGE" and event.get("fluctuation", 0) > 20:
                item_id = event.get("item_id")
                adaptations.append({
                    "original_item_id": item_id,
                    "action": "BUDGET_OPTIMIZE",
                    "reason": "Significant price increase"
                })
                logic.append(f"Detected significant price spike for {item_id}. Re-optimizing budget.")

        trace = RealTimeTrace(
            id=f"ADAPT_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            action="RECOMMENDATION_ADAPTATION",
            logic_chain=logic
        )
        
        return {
            "adaptations": adaptations,
            "adaptation_trace": trace
        }
