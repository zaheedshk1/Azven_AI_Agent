from typing import List, Dict, Any
from ..models.spatial_models import SpatialRelationship

class TopologyEngine:
    """
    Understands room connectivity and spatial hierarchy.
    """
    def build_topology(self, rooms: List[Dict[str, Any]]) -> List[SpatialRelationship]:
        relationships = []
        # Symbolic logic: Rooms are adjacent if they share a boundary reference
        # Data format: [{"id": "R1", "boundaries": ["B1", "B2"]}, {"id": "R2", "boundaries": ["B2", "B3"]}]
        for i in range(len(rooms)):
            for j in range(i + 1, len(rooms)):
                r1 = rooms[i]
                r2 = rooms[j]
                shared = set(r1.get("boundaries", [])) & set(r2.get("boundaries", []))
                if shared:
                    relationships.append(SpatialRelationship(
                        room_a=r1["id"],
                        room_b=r2["id"],
                        relationship="ADJACENT",
                        shared_length_mm=len(shared) * 1000.0 # Symbolic length
                    ))
        return relationships
