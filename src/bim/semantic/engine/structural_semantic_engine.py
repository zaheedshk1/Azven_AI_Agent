from typing import List, Dict, Any
from ..models.semantic_models import SemanticStructuralElement
from src.bim.ifc.models.ifc_models import IFCEntity

class StructuralSemanticEngine:
    """
    Identifies primary load-bearing elements and vertical support logic.
    """
    def interpret_structure(self, entities: List[IFCEntity]) -> List[SemanticStructuralElement]:
        structural_elements = []
        for e in entities:
            if e.properties.get("is_load_bearing"):
                role = "PRIMARY_SUPPORT"
                if e.ifc_type == "IfcColumn":
                    role = "POINT_SUPPORT"
                elif e.ifc_type == "IfcBeam":
                    role = "LATERAL_STABILITY"
                elif e.ifc_type == "IfcSlab":
                    role = "HORIZONTAL_DIAPHRAGM"
                    
                structural_elements.append(SemanticStructuralElement(
                    global_id=e.global_id,
                    type=e.ifc_type.replace("Ifc", "").upper(),
                    load_bearing_role=role
                ))
        return structural_elements
