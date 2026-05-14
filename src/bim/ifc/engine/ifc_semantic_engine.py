from typing import List, Dict, Any
from ..models.ifc_models import IFCEntity, BIMSemanticNode

class IFCSemanticEngine:
    """
    Transforms generic IFC entities into compliance-aware semantic nodes.
    """
    SEMANTIC_MAP = {
        "IfcWall": "ENCLOSURE",
        "IfcSlab": "ENCLOSURE",
        "IfcDoor": "ACCESS_POINT",
        "IfcWindow": "ACCESS_POINT",
        "IfcSpace": "SPATIAL_ZONE",
        "IfcStair": "VERTICAL_TRANSITION",
        "IfcColumn": "STRUCTURAL_SUPPORT",
        "IfcBeam": "STRUCTURAL_SUPPORT"
    }

    def extract_semantics(self, entities: List[IFCEntity]) -> List[BIMSemanticNode]:
        nodes = []
        for e in entities:
            semantic_type = self.SEMANTIC_MAP.get(e.ifc_type, "GENERIC_ELEMENT")
            tags = [e.ifc_type.upper()]
            if e.properties.get("is_load_bearing"):
                tags.append("LOAD_BEARING")
                
            nodes.append(BIMSemanticNode(
                node_id=f"SEM_{e.global_id}",
                semantic_type=semantic_type,
                entity_ref=e.global_id,
                tags=tags
            ))
        return nodes
