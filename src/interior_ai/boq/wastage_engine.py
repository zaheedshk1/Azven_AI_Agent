from typing import Dict

class WastageEngine:
    """
    Intelligent wastage logic for different interior materials.
    """
    
    def get_wastage_factor(self, material_id: str) -> float:
        factors = {
            "MARBLE": 1.15,
            "TILE": 1.08,
            "LAMINATE": 1.10,
            "VENEER": 1.20,
            "PLYWOOD": 1.12,
            "GYPSUM": 1.10,
            "PAINT": 1.10,
            "WALLPAPER": 1.15,
            "CARPET": 1.05
        }
        
        for key, val in factors.items():
            if key in material_id.upper():
                return val
        
        return 1.10 # Default 10%
