from typing import List, Dict, Any
from ..models.ifc_models import IFCEntity, IFCRelationship

class IFCValidationEngine:
    """
    Validates IFC data for structural and semantic integrity.
    """
    def validate_integrity(self, entities: List[IFCEntity], relationships: List[IFCRelationship]) -> List[str]:
        warnings = []
        entity_ids = {e.global_id for e in entities}
        
        # 1. Broken References
        for r in relationships:
            if r.relating_id not in entity_ids:
                warnings.append(f"Broken reference: Relating entity {r.relating_id} not found.")
            if r.related_id not in entity_ids:
                warnings.append(f"Broken reference: Related entity {r.related_id} not found.")
        
        # 2. Orphan Spaces
        spaces = [e for e in entities if e.ifc_type == "IfcSpace"]
        for s in spaces:
            has_bounds = any(r.relating_id == s.global_id and r.rel_type == "BOUNDS" for r in relationships)
            if not has_bounds:
                warnings.append(f"Orphan Space: {s.global_id} ({s.name}) has no defined boundaries.")
                
        # 3. Invalid Openings
        openings = [e for e in entities if e.ifc_type in ["IfcDoor", "IfcWindow"]]
        for o in openings:
            has_host = any(r.related_id == o.global_id and r.rel_type == "CONTAINS" for r in relationships)
            if not has_host:
                warnings.append(f"Invalid Opening: {o.global_id} is not hosted by any element.")
                
        return warnings
