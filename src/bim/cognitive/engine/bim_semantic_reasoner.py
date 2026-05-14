from typing import List, Dict, Any
from ..models.cognitive_models import BIMSemanticConclusion

class BIMSemanticReasoner:
    """
    Generates high-level holistic building interpretation.
    """
    def reason_semantics(self, context: Dict[str, Any]) -> List[BIMSemanticConclusion]:
        conclusions = []
        occupancy = context.get("occupancy", "RESIDENTIAL").upper()
        floors = context.get("floors", 1)
        
        if floors > 20 and occupancy == "MIXED_USE":
            conclusions.append(BIMSemanticConclusion(
                conclusion="High-complexity vertical urban structure.",
                supporting_facts=["Mixed-use occupancy", f"{floors} floors", "High vertical dependency"],
                confidence=0.95
            ))
        elif occupancy == "PUBLIC_ASSEMBLY":
            conclusions.append(BIMSemanticConclusion(
                conclusion="High-density gathering facility with complex egress requirements.",
                supporting_facts=["Public assembly occupancy", "Large clear spans likely"],
                confidence=0.9
            ))
        else:
            conclusions.append(BIMSemanticConclusion(
                conclusion=f"Standard {occupancy} building with baseline operational requirements.",
                supporting_facts=[f"{occupancy} occupancy"],
                confidence=0.85
            ))

        # Check for constraint intensity
        violations = context.get("violations", [])
        if len(violations) > 5:
            conclusions.append(BIMSemanticConclusion(
                conclusion="The model demonstrates significant multi-domain coordination instability.",
                supporting_facts=[f"{len(violations)} coordination conflicts detected"],
                confidence=0.92
            ))

        return conclusions
