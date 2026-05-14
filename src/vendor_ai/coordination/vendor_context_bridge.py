from typing import Dict, Any, List
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

class VendorContextBridge:
    """
    Bridge for interoperability between Vendor AI and other specialized agents.
    Exposes procurement intelligence to Interior, Client, and BOQ agents.
    """
    def __init__(self):
        self.service = vendor_semantic_service

    def get_procurement_context(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Processes a list of items (e.g. from BOQ or Interior) and adds procurement metadata.
        """
        context = {
            "processed_items": [],
            "brand_landscape": {},
            "budget_tier": "BUDGET",
            "logistics_summary": {
                "avg_lead_time": 0,
                "regions": set()
            }
        }
        
        total_lead_time = 0
        for item in items:
            # Classify product
            analysis = self.service.classify_product(item)
            prod = analysis["product"]
            
            # Analyze brand if available
            brand_name = item.get("brand")
            if brand_name:
                brand_analysis = self.service.classify_brand({"name": brand_name})
                context["brand_landscape"][brand_name] = brand_analysis["brand"]
            
            context["processed_items"].append({
                "item_id": item.get("id"),
                "procurement_metadata": prod["analysis"],
                "vendor_id": prod["vendor_id"]
            })
            
            total_lead_time += prod["analysis"]["lead_time_days"]
            
        if items:
            context["logistics_summary"]["avg_lead_time"] = total_lead_time / len(items)
            
        return context

# Global singleton
vendor_context_bridge = VendorContextBridge()
