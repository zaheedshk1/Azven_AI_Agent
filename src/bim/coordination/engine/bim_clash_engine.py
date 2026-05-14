from typing import List, Dict, Any
from ..models.coordination_models import BIMClash
from src.bim.ifc.models.ifc_models import IFCEntity

class BIMClashEngine:
    """
    Detects symbolic hard clashes between systems (e.g., HVAC vs Structural).
    """
    def detect_clashes(self, entities: List[IFCEntity], relationships: List[Any]) -> List[BIMClash]:
        clashes = []
        
        # Symbolic Hard Clash Detection
        # Example: Duct crossing Beam
        ducts = [e for e in entities if e.ifc_type == "IfcDuctSegment"]
        beams = [e for e in entities if e.ifc_type == "IfcBeam"]
        
        for d in ducts:
            for b in beams:
                # Symbolic intersection check
                if d.properties.get("elevation_m") == b.properties.get("elevation_m"):
                    clashes.append(BIMClash(
                        clash_id=f"CLASH_{d.global_id}_{b.global_id}",
                        type="HARD_CLASH",
                        elements=[d.global_id, b.global_id],
                        systems=["HVAC", "STRUCTURAL"],
                        severity="HIGH",
                        description=f"Duct {d.global_id} intersects structural beam {b.global_id}.",
                        recommendation="Lower duct elevation or reroute around beam."
                    ))
                    
        return clashes
