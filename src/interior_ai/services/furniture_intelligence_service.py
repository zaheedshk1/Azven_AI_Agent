from typing import List, Dict, Any, Optional
from ..models.furniture_models import FurnitureItem, FurnitureValidationReport, FurnitureLayoutSuggestion
from ..furniture.furniture_validator import FurnitureValidator
from ..furniture.layout_optimizer import LayoutOptimizer
from ..furniture.circulation_engine import CirculationEngine
from ..furniture.furniture_catalog import FurnitureCatalog
from shapely.geometry import box, Polygon

class FurnitureIntelligenceService:
    """
    Coordinates furniture intelligence and space planning.
    """
    
    def __init__(self):
        self.validator = FurnitureValidator()
        self.optimizer = LayoutOptimizer()
        self.circulation_engine = CirculationEngine()
        self.catalog = FurnitureCatalog()

    def analyze_layout(self, session_id: str, items_data: List[Dict[str, Any]], room_geometry: Dict[str, Any]) -> Dict[str, Any]:
        items = self._parse_items(items_data)
        room_poly = self._parse_room_geometry(room_geometry)
        
        validation = self.validator.validate_layout(session_id, items, room_poly)
        suggestions = self.optimizer.suggest_improvements(items, room_poly)
        bottlenecks = self.circulation_engine.get_circulation_bottlenecks(room_poly, items)
        
        return {
            "session_id": session_id,
            "validation": validation.model_dump(),
            "suggestions": [s.model_dump() for s in suggestions],
            "circulation_bottlenecks": bottlenecks,
            "overall_score": validation.usability_score
        }

    def _parse_items(self, items_data: List[Dict[str, Any]]) -> List[FurnitureItem]:
        items = []
        for d in items_data:
            f_type = d.get("type")
            dimensions = self.catalog.get_dimensions(f_type)
            if not dimensions: continue
            
            items.append(FurnitureItem(
                item_id=d.get("item_id"),
                type=f_type,
                category=d.get("category", "GENERAL"),
                position=d.get("position", [0, 0, 0]),
                dimensions=dimensions,
                metadata=d.get("metadata", {})
            ))
        return items

    def _parse_room_geometry(self, room_geometry: Dict[str, Any]) -> Polygon:
        # Simplified parsing: assume room is a rectangle for now or use provided bounds/polygon
        poly_data = room_geometry.get("polygon")
        if poly_data:
            return Polygon(poly_data)
        
        bounds = room_geometry.get("bounds", [0, 0, 5000, 5000])
        return box(*bounds)
