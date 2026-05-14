from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import ProcurementRisk

class ProcurementRiskEngine:
    def detect_risks(self, item: Dict[str, Any], lead_time_info: Dict[str, Any]) -> List[ProcurementRisk]:
        """
        Detects procurement risks based on lead time, origin, and item type.
        """
        risks = []
        
        if lead_time_info.get("is_imported"):
            risks.append(ProcurementRisk(
                risk_level="MEDIUM",
                risk_type="LOGISTICS",
                description="Imported item may face customs or shipping delays.",
                mitigation_strategy="Place order 30 days in advance of requirement."
            ))
            
        if lead_time_info.get("total_estimated_days", 0) > 60:
            risks.append(ProcurementRisk(
                risk_level="HIGH",
                risk_type="DELAY",
                description="Long lead time detected. High risk of schedule impact.",
                mitigation_strategy="Monitor production weekly."
            ))
            
        if item.get("custom_fabrication"):
            risks.append(ProcurementRisk(
                risk_level="LOW",
                risk_type="QUALITY",
                description="Custom fabrication requires strict quality checks at factory.",
                mitigation_strategy="Schedule mid-production inspection."
            ))
            
        return risks
