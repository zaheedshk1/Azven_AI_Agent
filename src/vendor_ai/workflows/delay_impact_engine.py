from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import DeliveryDependency

class DelayImpactEngine:
    def analyze_delay_impact(self, delayed_item_id: str, delay_days: int, dependencies: List[DeliveryDependency]) -> Dict[str, Any]:
        """
        Analyzes how a delay in one item impacts others based on dependencies.
        """
        impacted_items = []
        
        # Simple one-level propagation for now
        for dep in dependencies:
            if dep.dependent_on_item_id == delayed_item_id:
                impacted_items.append({
                    "item_id": dep.item_id,
                    "delay_days": delay_days,
                    "reason": f"Dependency: {dep.dependency_type} {delayed_item_id}"
                })
                
        return {
            "delayed_item_id": delayed_item_id,
            "delay_days": delay_days,
            "impact_count": len(impacted_items),
            "impacted_items": impacted_items
        }
