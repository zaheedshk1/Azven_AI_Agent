from typing import List, Dict, Any
from ..models.semantic_models import SemanticSpace
from src.bim.ifc.models.ifc_models import IFCEntity, IFCRelationship

class SpatialSemanticEngine:
    """
    Interprets space functions (Bedroom, Kitchen, Corridor) based on BIM context.
    """
    def interpret_space(self, space: IFCEntity, relationships: List[IFCRelationship]) -> SemanticSpace:
        name = (space.name or "").upper()
        area = space.properties.get("area_sqm", 0.0)
        floor = space.properties.get("floor_number", 0)
        
        # Determine function
        function = "GENERIC_SPACE"
        if "BEDROOM" in name or "BED" in name:
            function = "BEDROOM"
        elif "KITCHEN" in name or "KIT" in name:
            function = "KITCHEN"
        elif "TOILET" in name or "BATH" in name or "WC" in name:
            function = "TOILET"
        elif "CORRIDOR" in name or "HALLWAY" in name or "PASSAGE" in name:
            function = "CORRIDOR"
        elif "LIVING" in name or "LOUNGE" in name:
            function = "LIVING_ROOM"
        elif "STAIR" in name:
            function = "STAIRWELL"
            
        # Determine zone
        zone = "SEMI_PUBLIC"
        if function in ["BEDROOM", "TOILET"]:
            zone = "PRIVATE"
        elif function in ["LIVING_ROOM", "LOBBY"]:
            zone = "PUBLIC"
        elif function == "CORRIDOR":
            zone = "CIRCULATION"
        elif "SERVICE" in name or "UTIL" in name:
            zone = "SERVICE"
            
        return SemanticSpace(
            global_id=space.global_id,
            function=function,
            zone=zone,
            area_sqm=area,
            natural_light_access=space.properties.get("has_window", False),
            metadata=space.properties
        )
