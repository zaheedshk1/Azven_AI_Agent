from typing import List, Dict, Any
from ..models.semantic_models import SemanticRelationship, SemanticSpace, SemanticWall, SemanticDoor
from src.bim.ifc.models.ifc_models import IFCRelationship

class SemanticRelationshipEngine:
    """
    Generates intelligent semantic links like ROOM_CONNECTED_TO_CORRIDOR.
    """
    def generate_relationships(self, 
                               spaces: List[SemanticSpace], 
                               walls: List[SemanticWall], 
                               doors: List[SemanticDoor],
                               ifc_rels: List[IFCRelationship]) -> List[SemanticRelationship]:
        semantic_rels = []
        
        # 1. Access point connections
        door_map = {d.global_id: d for d in doors}
        space_map = {s.global_id: s for s in spaces}
        
        for r in ifc_rels:
            if r.rel_type == "CONTAINS" and r.related_id in door_map:
                # Door contained in Wall
                semantic_rels.append(SemanticRelationship(
                    type="DOOR_PROVIDES_ACCESS",
                    source_id=r.related_id,
                    target_id=r.relating_id
                ))
            
            if r.rel_type == "BOUNDS" and r.relating_id in space_map:
                # Space bounded by Wall
                semantic_rels.append(SemanticRelationship(
                    type="WALL_BOUNDS_SPACE",
                    source_id=r.related_id,
                    target_id=r.relating_id
                ))

        return semantic_rels
