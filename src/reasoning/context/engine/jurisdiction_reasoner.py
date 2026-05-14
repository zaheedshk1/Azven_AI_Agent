from typing import List, Dict, Any, Optional
from src.knowledge.validation.engine.jurisdiction_resolver import JurisdictionResolver

class JurisdictionReasoner:
    """
    Explains the contextual authority of rules based on jurisdiction.
    """
    @staticmethod
    def reason_authority(jurisdiction: str, rules_involved: List[str]) -> Dict[str, Any]:
        priority = JurisdictionResolver.get_priority_score(jurisdiction)
        
        explanation = {
            "authority": jurisdiction,
            "priority_score": priority,
            "hierarchy": "LOCAL > UDCPR > NBC > GLOBAL",
            "contextual_reasoning": f"Applying rules from {jurisdiction} as the primary authority."
        }
        
        if jurisdiction.upper() == "LOCAL":
            explanation["contextual_reasoning"] += " Local bylaws have the highest precedence in architectural compliance."
        elif jurisdiction.upper() == "NBC":
            explanation["contextual_reasoning"] += " NBC serves as the baseline national standard when local bylaws are absent or less strict."
            
        return explanation
