from typing import List, Dict, Any, Optional
from src.planning.constraints.models.constraint_model import ConstraintViolation

class DimensionalEngine:
    """
    Validates dimensional constraints for corridors, stairs, rooms, and clearances.
    """
    
    def __init__(self):
        self.standards = {
            "corridor_width": {"min": 1000, "unit": "mm", "source": "NBC"},
            "stair_width": {"min": 1200, "unit": "mm", "source": "NBC"},
            "door_width": {"min": 900, "unit": "mm", "source": "NBC"},
            "room_area_min": {"min": 9.5, "unit": "sqm", "source": "NBC"},
            "ceiling_height": {"min": 2750, "unit": "mm", "source": "NBC"}
        }

    def validate_dimensions(self, dims: Dict[str, Any]) -> List[ConstraintViolation]:
        """
        Checks input dimensions against NBC/UDCPR standards.
        """
        violations = []
        for key, value in dims.items():
            if key in self.standards:
                std = self.standards[key]
                if value < std["min"]:
                    violations.append(ConstraintViolation(
                        constraint_id=f"DIM_{key.upper()}",
                        element=key,
                        actual_value=value,
                        expected_range=f">= {std['min']}{std['unit']}",
                        severity="HIGH",
                        reason=f"{key} is below {std['source']} minimum of {std['min']}{std['unit']}."
                    ))
        return violations
