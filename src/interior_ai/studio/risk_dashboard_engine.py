from typing import List, Dict, Any
from ..models.studio_models import InteriorRiskScore

class RiskDashboardEngine:
    """
    Generates live risk scores for interior design quality.
    """
    
    def calculate_risks(self, elements: List[Dict[str, Any]], context: Dict[str, Any]) -> List[InteriorRiskScore]:
        risks = []
        
        # 1. Circulation Risk
        circulation_findings = []
        circ_score = 0.9
        for e in elements:
            if "clearance" in e and e["clearance"] < 600: # Example 600mm threshold
                circulation_findings.append(f"Tight clearance for {e.get('name', 'item')}: {e['clearance']}mm")
                circ_score -= 0.1
        
        risks.append(InteriorRiskScore(
            category="Circulation",
            score=max(0.0, circ_score),
            status="HEALTHY" if circ_score > 0.8 else "WARNING" if circ_score > 0.5 else "CRITICAL",
            findings=circulation_findings
        ))
        
        # 2. Style Consistency Risk
        style_score = context.get("style_consistency", 1.0)
        risks.append(InteriorRiskScore(
            category="Style Consistency",
            score=style_score,
            status="HEALTHY" if style_score > 0.8 else "WARNING" if style_score > 0.5 else "CRITICAL",
            findings=context.get("style_violations", [])
        ))
        
        # 3. Budget Risk
        budget_score = 1.0
        budget_findings = []
        current_cost = context.get("current_cost", 0.0)
        target_budget = context.get("target_budget_value", 0.0)
        
        if target_budget > 0 and current_cost > target_budget:
            diff_pct = (current_cost - target_budget) / target_budget
            budget_score = max(0.0, 1.0 - diff_pct)
            budget_findings.append(f"Budget exceeded by {diff_pct:.1%}")
            
        risks.append(InteriorRiskScore(
            category="Budget Health",
            score=budget_score,
            status="HEALTHY" if budget_score > 0.9 else "WARNING" if budget_score > 0.7 else "CRITICAL",
            findings=budget_findings
        ))
        
        return risks
