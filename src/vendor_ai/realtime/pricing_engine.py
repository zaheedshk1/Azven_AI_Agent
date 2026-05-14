from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import PricingUpdate, RealTimeAlert
import uuid

class DynamicPricingEngine:
    def process_price_change(self, item_id: str, old_price: float, new_price: float) -> PricingUpdate:
        """Calculates price fluctuations."""
        fluctuation = 0
        if old_price > 0:
            fluctuation = ((new_price - old_price) / old_price) * 100
            
        return PricingUpdate(
            item_id=item_id,
            old_price=old_price,
            new_price=new_price,
            fluctuation_percentage=round(fluctuation, 2),
            reason="Market adjustment"
        )

    def detect_pricing_risks(self, pricing_updates: List[PricingUpdate]) -> List[RealTimeAlert]:
        """Detects significant price spikes and generates alerts."""
        alerts = []
        for update in pricing_updates:
            if update.fluctuation_percentage > 15:
                alerts.append(RealTimeAlert(
                    id=f"ALT_{uuid.uuid4().hex[:6]}",
                    severity="HIGH",
                    alert_type="PRICE_SPIKE",
                    message=f"Item {update.item_id} price increased by {update.fluctuation_percentage}%. Budget impact detected.",
                    impacted_items=[update.item_id]
                ))
        return alerts
