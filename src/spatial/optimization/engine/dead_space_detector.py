from typing import List, Dict, Any
from ..models.optimization_models import DeadSpaceReport, OptimizationRecommendation

class DeadSpaceDetector:
    """
    Detects unusable corners, oversized corridors, and isolated pockets.
    """
    def detect(self, elements: List[Dict[str, Any]]) -> DeadSpaceReport:
        pockets = []
        total_wasted = 0.0
        
        for e in elements:
            # Check for high aspect ratio or irregular shapes that might cause dead space
            # Dummy logic for symbolic representation
            area = e.get("area_sqm", 0)
            usable_area = e.get("usable_area_sqm", area)
            
            if usable_area < area * 0.8:
                wasted = area - usable_area
                pockets.append({
                    "element_id": e.get("id"),
                    "wasted_sqm": wasted,
                    "reason": "Irregular geometry or excessive circulation requirements"
                })
                total_wasted += wasted
                
            # Check for oversized circulation elements
            if e.get("type") == "CORRIDOR" and area > 50: # Example threshold
                wasted = area * 0.2
                pockets.append({
                    "element_id": e.get("id"),
                    "wasted_sqm": wasted,
                    "reason": "Oversized circulation zone"
                })
                total_wasted += wasted

        return DeadSpaceReport(
            detected_pockets=pockets,
            total_wasted_sqm=total_wasted,
            impact_level="HIGH" if total_wasted > 20 else "MEDIUM" if total_wasted > 5 else "LOW"
        )

    def generate_recommendations(self, report: DeadSpaceReport) -> List[OptimizationRecommendation]:
        recs = []
        for pocket in report.detected_pockets:
            recs.append(OptimizationRecommendation(
                recommendation_id=f"RE_DEAD_{pocket['element_id']}",
                type="SPACE_USAGE",
                detection=f"Dead space pocket in {pocket['element_id']}",
                impact="Reduced usable efficiency",
                recommendation="Convert unusable area into storage niche or built-in furniture",
                priority="MEDIUM",
                score_improvement=5.0
            ))
        return recs
