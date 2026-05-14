from typing import List, Dict, Any, Tuple
from ..ontology.room_types import RoomType
from .furniture_dimensions import FurnitureDimension

class PlacementRules:
    """
    Symbolic heuristics for furniture placement.
    """
    
    @staticmethod
    def get_placement_heuristics(furniture_type: str, room_type: RoomType) -> List[str]:
        rules = []
        
        if "BED" in furniture_type:
            rules.append("Prioritize headboard against solid wall")
            rules.append("Maintain 600mm side clearance for movement")
            rules.append("Avoid direct alignment with toilet door for privacy/vaste")
            
        if "SOFA" in furniture_type:
            rules.append("Face primary focal point (TV or Window)")
            rules.append("Ensure 900mm clearance from coffee table or other seating")
            
        if "WARDROBE" in furniture_type:
            rules.append("Ensure 900mm front clearance for door opening")
            rules.append("Avoid blocking natural light from windows")
            
        if "DINING_TABLE" in furniture_type:
            rules.append("Maintain 900mm perimeter for chair pullout and circulation")
            
        return rules

    @staticmethod
    def is_valid_placement(furniture_type: str, room_type: RoomType, position: List[float], room_geometry: Dict[str, Any]) -> Tuple[bool, List[str]]:
        # Simplified symbolic validation
        reasons = []
        valid = True
        
        # Example rule: Beds should be in private zones (Bedrooms)
        if "BED" in furniture_type and room_type not in [RoomType.BEDROOM, RoomType.MASTER_BEDROOM, RoomType.KIDS_BEDROOM]:
            valid = False
            reasons.append(f"{furniture_type} placement in {room_type} is unusual")
            
        return valid, reasons
