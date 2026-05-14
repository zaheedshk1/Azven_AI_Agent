from typing import List, Dict, Any, Set
from ..models.ifc_models import IFCRelationship

class IFCRelationshipEngine:
    """
    Maps connections between building elements and validates connectivity.
    """
    def map_relationships(self, relationships: List[IFCRelationship]) -> Dict[str, List[str]]:
        """Returns a map of relating_id -> List[related_id]"""
        rel_map = {}
        for r in relationships:
            if r.relating_id not in rel_map:
                rel_map[r.relating_id] = []
            rel_map[r.relating_id].append(r.related_id)
        return rel_map

    def get_related_entities(self, entity_id: str, relationships: List[IFCRelationship], rel_type: str = None) -> List[str]:
        related = []
        for r in relationships:
            if r.relating_id == entity_id:
                if not rel_type or r.rel_type == rel_type:
                    related.append(r.related_id)
            elif r.related_id == entity_id: # Check inverse as well
                 if not rel_type or r.rel_type == rel_type:
                    related.append(r.relating_id)
        return list(set(related))
