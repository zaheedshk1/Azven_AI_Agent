from typing import List, Dict, Any
from ..models.cognitive_models import BIMBuildingInsight

class BIMBuildingIntelligenceEngine:
    """
    Generates high-level building-wide insights.
    """
    def generate_insights(self, context: Dict[str, Any]) -> List[BIMBuildingInsight]:
        insights = []
        
        # Circulation Insight
        if context.get("corridor_width", 1200) < 1500 and context.get("occupancy") == "COMMERCIAL":
            insights.append(BIMBuildingInsight(
                insight_type="CIRCULATION_CONSTRAINT",
                observation="The building is circulation-constrained.",
                implication="Reduced user comfort and potential evacuation bottlenecks.",
                evidence=["Corridor width below 1500mm", "Commercial occupancy type"]
            ))
            
        # Operational Insight
        if any("STACK" in v.upper() for v in context.get("violations", [])):
            insights.append(BIMBuildingInsight(
                insight_type="OPERATIONAL_INEFFICIENCY",
                observation="The wet-area planning is operationally inefficient.",
                implication="Increased maintenance costs and higher risk of plumbing failure.",
                evidence=["Misaligned plumbing stacks detected"]
            ))

        # Coordination Insight
        if len(context.get("violations", [])) > 10:
            insights.append(BIMBuildingInsight(
                insight_type="COORDINATION_INSTABILITY",
                observation="The structure-MEP coordination quality is unstable.",
                implication="High risk of on-site redesign and construction delays.",
                evidence=[f"{len(context.get('violations', []))} violations detected"]
            ))

        return insights
