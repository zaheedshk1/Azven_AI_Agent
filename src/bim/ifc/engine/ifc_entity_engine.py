from typing import List, Dict, Any, Type
from ..models.ifc_models import (
    IFCEntity, IFCWall, IFCDoor, IFCWindow, IFCSlab, 
    IFCSpace, IFCStair, IFCColumn, IFCBeam
)

class IFCEntityEngine:
    """
    Extracts and categorizes specific BIM objects from generic IFC entities.
    """
    TYPE_MAP: Dict[str, Type[IFCEntity]] = {
        "IfcWall": IFCWall,
        "IfcDoor": IFCDoor,
        "IfcWindow": IFCWindow,
        "IfcSlab": IFCSlab,
        "IfcSpace": IFCSpace,
        "IfcStair": IFCStair,
        "IfcColumn": IFCColumn,
        "IfcBeam": IFCBeam
    }

    def categorize_entities(self, entities: List[IFCEntity]) -> List[IFCEntity]:
        typed_entities = []
        for e in entities:
            typed_cls = self.TYPE_MAP.get(e.ifc_type, IFCEntity)
            # Create typed instance using the raw dict representation
            try:
                typed_entities.append(typed_cls(**e.model_dump()))
            except Exception:
                typed_entities.append(e) # Fallback to generic if validation fails
        return typed_entities
