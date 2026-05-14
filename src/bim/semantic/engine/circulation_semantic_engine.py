from typing import List, Dict, Any
from ..models.semantic_models import SemanticCirculation, SemanticVerticalCore
from src.bim.ifc.models.ifc_models import IFCEntity, IFCRelationship

class CirculationSemanticEngine:
    """
    Analyzes movement paths, emergency routes, and vertical circulation cores.
    """
    def identify_circulation(self, spaces: List[IFCEntity], stairs: List[IFCEntity]) -> List[SemanticCirculation]:
        paths = []
        
        # Horizontal circulation
        corridors = [s for s in spaces if "CORRIDOR" in (s.name or "").upper()]
        for c in corridors:
            paths.append(SemanticCirculation(
                path_id=f"PATH_{c.global_id}",
                type="HORIZONTAL",
                elements=[c.global_id],
                metadata=c.properties
            ))
            
        # Vertical circulation
        for s in stairs:
            paths.append(SemanticCirculation(
                path_id=f"VERT_{s.global_id}",
                type="VERTICAL",
                elements=[s.global_id],
                metadata=s.properties
            ))
            
        return paths

    def identify_vertical_cores(self, stairs: List[IFCEntity], lifts: List[IFCEntity]) -> List[SemanticVerticalCore]:
        # Simplistic grouping of stairs and lifts into cores if they are adjacent
        # (Symbolic representation)
        cores = []
        if stairs or lifts:
            core_elements = [e.global_id for e in stairs + lifts]
            cores.append(SemanticVerticalCore(
                core_id="CORE_01",
                elements=core_elements,
                floors_served=[0, 1] # Dummy floor list
            ))
        return cores
