from typing import List, Dict, Any
from ..models.semantic_models import SemanticClassification, SemanticWall, SemanticDoor
from src.bim.ifc.models.ifc_models import IFCEntity, IFCRelationship

class SemanticClassifier:
    """
    Categorizes IFC entities into architectural roles like load-bearing, facade, etc.
    """
    def classify_wall(self, wall: IFCEntity) -> SemanticWall:
        is_load_bearing = wall.properties.get("is_load_bearing", False)
        is_external = wall.properties.get("is_external", False)
        
        category = "ENCLOSURE"
        sub_category = "INTERIOR_PARTITION"
        
        if is_load_bearing and is_external:
            sub_category = "LOAD_BEARING_FACADE"
        elif is_load_bearing:
            sub_category = "LOAD_BEARING_WALL"
        elif is_external:
            sub_category = "FACADE_WALL"
            
        return SemanticWall(
            global_id=wall.global_id,
            classification=SemanticClassification(category=category, sub_category=sub_category),
            is_external=is_external,
            is_load_bearing=is_load_bearing,
            metadata=wall.properties
        )

    def classify_door(self, door: IFCEntity) -> SemanticDoor:
        is_emergency = door.properties.get("is_emergency_exit", False)
        is_accessible = door.properties.get("is_accessible", True)
        
        sub_category = "INTERNAL_DOOR"
        if is_emergency:
            sub_category = "EMERGENCY_EXIT"
            
        return SemanticDoor(
            global_id=door.global_id,
            classification=SemanticClassification(category="OPENING", sub_category=sub_category),
            is_emergency_exit=is_emergency,
            is_accessible=is_accessible,
            metadata=door.properties
        )
