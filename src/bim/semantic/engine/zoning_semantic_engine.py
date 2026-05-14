from typing import List, Dict, Any
from ..models.semantic_models import SemanticZone, SemanticSpace

class ZoningSemanticEngine:
    """
    Classifies building areas into PUBLIC, PRIVATE, SERVICE zones.
    """
    def generate_zones(self, spaces: List[SemanticSpace]) -> List[SemanticZone]:
        zone_map = {}
        for s in spaces:
            if s.zone not in zone_map:
                zone_map[s.zone] = []
            zone_map[s.zone].append(s.global_id)
            
        zones = []
        for zone_type, space_ids in zone_map.items():
            hierarchy = 0
            if zone_type == "PUBLIC": hierarchy = 1
            elif zone_type == "SEMI_PUBLIC": hierarchy = 2
            elif zone_type == "PRIVATE": hierarchy = 3
            elif zone_type == "SERVICE": hierarchy = 4
            
            zones.append(SemanticZone(
                zone_id=f"ZONE_{zone_type}",
                type=zone_type,
                spaces=space_ids,
                access_hierarchy=hierarchy
            ))
        return zones
