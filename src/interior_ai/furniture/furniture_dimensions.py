from typing import Dict, Any, List, Optional
from pydantic import BaseModel

class FurnitureDimension(BaseModel):
    width: float # in mm
    depth: float # in mm
    height: float # in mm
    clearance_front: float = 750 # mm
    clearance_sides: float = 450 # mm
    clearance_back: float = 0 # mm
    interaction_zone: float = 900 # mm
    access_zone: float = 600 # mm

FURNITURE_DIMENSIONS: Dict[str, FurnitureDimension] = {
    # Bedroom
    "KING_BED": FurnitureDimension(width=1980, depth=2130, height=450, clearance_sides=600, clearance_front=900),
    "QUEEN_BED": FurnitureDimension(width=1520, depth=2130, height=450, clearance_sides=600, clearance_front=750),
    "SIDE_TABLE": FurnitureDimension(width=450, depth=450, height=450, clearance_front=300),
    "WARDROBE": FurnitureDimension(width=1200, depth=600, height=2100, clearance_front=900), # for door swing
    "DRESSER": FurnitureDimension(width=900, depth=450, height=750, clearance_front=750),
    
    # Living
    "SOFA_3_SEATER": FurnitureDimension(width=2100, depth=900, height=850, clearance_front=900),
    "SOFA_2_SEATER": FurnitureDimension(width=1500, depth=900, height=850, clearance_front=900),
    "L_SOFA": FurnitureDimension(width=2700, depth=1800, height=850, clearance_front=1000),
    "TV_UNIT": FurnitureDimension(width=1800, depth=450, height=450, clearance_front=1500), # viewing distance factor
    "COFFEE_TABLE": FurnitureDimension(width=1200, depth=600, height=400, clearance_sides=450, clearance_front=450),
    "RECLINER": FurnitureDimension(width=900, depth=1000, height=1000, clearance_front=1200),
    
    # Dining
    "DINING_TABLE_4": FurnitureDimension(width=900, depth=900, height=750, clearance_sides=900, clearance_front=900), # chair pullout
    "DINING_TABLE_6": FurnitureDimension(width=1500, depth=900, height=750, clearance_sides=900, clearance_front=900),
    "CROCKERY_UNIT": FurnitureDimension(width=1200, depth=400, height=900, clearance_front=750),
    
    # Workspace
    "OFFICE_DESK": FurnitureDimension(width=1200, depth=600, height=750, clearance_front=900),
    "ERGONOMIC_CHAIR": FurnitureDimension(width=650, depth=650, height=1000, clearance_front=450, clearance_sides=450),
    "BOOKSHELF": FurnitureDimension(width=900, depth=300, height=1800, clearance_front=600),
    
    # Toilet
    "WC": FurnitureDimension(width=400, depth=700, height=400, clearance_front=600, clearance_sides=450),
    "WASH_BASIN": FurnitureDimension(width=600, depth=500, height=850, clearance_front=750),
    "SHOWER_UNIT": FurnitureDimension(width=900, depth=900, height=2100, clearance_front=600)
}
