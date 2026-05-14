from typing import List, Dict, Any
from ..models.ifc_models import IFCEntity, IFCRelationship

class IFCHierarchyEngine:
    """
    Builds the building level and story hierarchy from IFC data.
    """
    def build_hierarchy(self, entities: List[IFCEntity], relationships: List[IFCRelationship]) -> Dict[str, List[str]]:
        hierarchy = {}
        # Identify levels
        levels = [e for e in entities if e.ifc_type == "IfcBuildingStorey"]
        if not levels:
            # Fallback: group by properties or metadata
            levels_detected = sorted(list(set(e.properties.get("level", "0") for e in entities)))
            for l in levels_detected:
                hierarchy[f"Level_{l}"] = [e.global_id for e in entities if e.properties.get("level") == l]
        else:
            for lvl in levels:
                related = [r.related_id for r in relationships if r.relating_id == lvl.global_id]
                hierarchy[lvl.name or lvl.global_id] = related
                
        return hierarchy
