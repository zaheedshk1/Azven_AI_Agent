from typing import List, Dict, Any
from shapely.geometry import Polygon, LineString, MultiPolygon
from shapely.ops import unary_union
from ..models.furniture_models import FurnitureItem
from .clearance_engine import ClearanceEngine

class CirculationEngine:
    """
    Analyzes human movement paths and usable clearance maps.
    """
    
    def __init__(self):
        self.clearance_engine = ClearanceEngine()

    def calculate_usable_area(self, room_polygon: Polygon, items: List[FurnitureItem]) -> Polygon:
        # Subtract furniture polygons from room polygon
        furniture_polys = []
        for item in items:
            poly = self.clearance_engine.calculate_furniture_polygon(item.position, item.dimensions)
            furniture_polys.append(poly)
            
        combined_furniture = unary_union(furniture_polys)
        usable_area = room_polygon.difference(combined_furniture)
        return usable_area

    def check_circulation_path(self, room_polygon: Polygon, items: List[FurnitureItem], start: List[float], end: List[float], min_width: float = 900) -> bool:
        # Check if a path of min_width exists between start and end
        usable_area = self.calculate_usable_area(room_polygon, items)
        path = LineString([start, end])
        
        # Buffer the path to check width
        buffered_path = path.buffer(min_width / 2, cap_style=2)
        
        # If buffered path is contained within usable area, circulation is good
        return usable_area.contains(buffered_path)

    def get_circulation_bottlenecks(self, room_polygon: Polygon, items: List[FurnitureItem], min_width: float = 750) -> List[Dict[str, Any]]:
        # Detect narrow passages
        usable_area = self.calculate_usable_area(room_polygon, items)
        # This is complex to implement fully, let's use a simplified approach:
        # erosion and dilation to find disconnected parts or narrow spots
        eroded = usable_area.buffer(-min_width/2)
        dilated = eroded.buffer(min_width/2)
        
        bottlenecks = []
        if not dilated.equals(usable_area):
            diff = usable_area.difference(dilated)
            if not diff.is_empty:
                bottlenecks.append({
                    "type": "NARROW_PASSAGE",
                    "geometry": list(diff.bounds),
                    "message": f"Circulation path narrower than {min_width}mm detected"
                })
        return bottlenecks
