from typing import List, Dict, Any
from ..ontology.furniture_types import FurnitureType, FurnitureCategory
from .furniture_dimensions import FURNITURE_DIMENSIONS, FurnitureDimension

class FurnitureCatalog:
    """
    Symbolic furniture catalog with dimensional data.
    """
    
    @staticmethod
    def get_catalog() -> Dict[str, Dict[str, Any]]:
        catalog = {}
        for f_type in FurnitureType:
            dimensions = FURNITURE_DIMENSIONS.get(f_type.value)
            if dimensions:
                catalog[f_type.value] = {
                    "type": f_type.value,
                    "dimensions": dimensions.model_dump(),
                    "category": FurnitureCatalog._infer_category(f_type)
                }
        return catalog

    @staticmethod
    def _infer_category(f_type: FurnitureType) -> str:
        name = f_type.name
        if any(x in name for x in ["BED", "WARDROBE", "DRESSER", "SIDE_TABLE"]):
            return "BEDROOM"
        if any(x in name for x in ["SOFA", "TV", "COFFEE", "ARMCHAIR"]):
            return "LIVING"
        if any(x in name for x in ["DINING", "CROCKERY"]):
            return "DINING"
        if any(x in name for x in ["DESK", "CHAIR", "BOOKSHELF"]):
            return "WORKSPACE"
        if any(x in name for x in ["WC", "BASIN", "SHOWER", "TUB"]):
            return "TOILET"
        return "GENERAL"

    @staticmethod
    def get_dimensions(furniture_type: str) -> Optional[FurnitureDimension]:
        return FURNITURE_DIMENSIONS.get(furniture_type)
