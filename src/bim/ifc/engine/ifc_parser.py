from typing import List, Dict, Any
from ..models.ifc_models import IFCEntity, IFCRelationship, IFCProject

class IFCParser:
    """
    Symbolic parser for IFC-like data.
    """
    def parse_raw(self, data: Dict[str, Any]) -> IFCProject:
        project_id = data.get("project_id", "UNK_PROJ")
        site_name = data.get("site_name", "UNK_SITE")
        levels = data.get("levels", [])
        
        entities_raw = data.get("entities", [])
        relationships_raw = data.get("relationships", [])
        
        entities = [IFCEntity(**e) for e in entities_raw]
        relationships = [IFCRelationship(**r) for r in relationships_raw]
        
        return IFCProject(
            project_id=project_id,
            site_name=site_name,
            levels=levels,
            entities=entities,
            relationships=relationships
        )
