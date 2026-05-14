from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import LeadTimeInfo

class LeadTimeForecastEngine:
    def forecast_lead_time(self, item: Dict[str, Any]) -> LeadTimeInfo:
        """
        Calculates lead time based on item category, origin, and customization.
        """
        category = item.get("category", "").upper()
        is_imported = item.get("is_imported", False)
        is_custom = item.get("custom_fabrication", False)
        
        # Base lead times
        base_manufacturing = 7
        base_transit = 2
        
        if is_custom:
            base_manufacturing += 14 # Custom fabrication takes longer
        
        if is_imported:
            base_transit += 30 # Shipping from abroad
            
        # Category specific adjustments
        cat_adj = {
            "FURNITURE": 14,
            "MARBLE": 10,
            "LIGHTING": 5,
            "FLOORING": 7
        }
        
        base_manufacturing += cat_adj.get(category, 0)
        
        buffer = int((base_manufacturing + base_transit) * 0.15) # 15% buffer
        
        return LeadTimeInfo(
            manufacturing_days=base_manufacturing,
            transit_days=base_transit,
            buffer_days=buffer,
            total_estimated_days=base_manufacturing + base_transit + buffer,
            is_imported=is_imported,
            custom_fabrication=is_custom
        )
