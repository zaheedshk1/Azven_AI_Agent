from typing import List, Dict, Any, Optional
from shapely.geometry import box, Polygon, Point
from shapely.affinity import rotate, translate
from .furniture_dimensions import FurnitureDimension

class ClearanceEngine:
    """
    Validates furniture clearance and detects collisions using Shapely.
    """
    
    def calculate_furniture_polygon(self, position: List[float], dimensions: FurnitureDimension) -> Polygon:
        # position: [x, y, rotation_deg]
        x, y, rot = position
        w, d = dimensions.width, dimensions.depth
        
        # Create base box centered at origin
        base_poly = box(-w/2, -d/2, w/2, d/2)
        
        # Rotate and translate
        rotated = rotate(base_poly, rot, origin=(0, 0))
        translated = translate(rotated, x, y)
        
        return translated

    def calculate_clearance_polygon(self, position: List[float], dimensions: FurnitureDimension) -> Polygon:
        x, y, rot = position
        w, d = dimensions.width, dimensions.depth
        cf = dimensions.clearance_front
        cs = dimensions.clearance_sides
        cb = dimensions.clearance_back
        
        # Clearance zone is typically in front and sides
        # Let's simplify: a box that includes the furniture + clearance
        clearance_poly = box(-w/2 - cs, -d/2 - cb, w/2 + cs, d/2 + cf)
        
        # Rotate and translate
        rotated = rotate(clearance_poly, rot, origin=(0, 0))
        translated = translate(rotated, x, y)
        
        return translated

    def detect_collision(self, poly1: Polygon, poly2: Polygon) -> bool:
        return poly1.intersects(poly2) and not poly1.touches(poly2)

    def check_boundary_collision(self, furniture_poly: Polygon, room_poly: Polygon) -> bool:
        """Returns True if furniture is NOT fully contained within the room."""
        return not room_poly.contains(furniture_poly)
