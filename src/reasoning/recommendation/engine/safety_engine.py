from typing import List, Dict, Any

class SafetyEngine:
    """
    Prioritizes recommendations based on a deterministic safety hierarchy.
    1. Life Safety
    2. Fire Safety
    3. Accessibility
    4. Structural Safety
    5. Functional Flow
    6. Comfort
    7. Cost
    """
    HIERARCHY = {
        "LIFE_SAFETY": 1,
        "FIRE_SAFETY": 2,
        "ACCESSIBILITY": 3,
        "STRUCTURAL": 4,
        "FUNCTIONAL": 5,
        "COMFORT": 6,
        "COST": 7
    }

    @classmethod
    def get_priority_level(cls, category: str) -> int:
        return cls.HIERARCHY.get(category.upper(), 5) # Default to Functional

    @classmethod
    def rank_by_safety(cls, recommendations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return sorted(recommendations, key=lambda x: x.get("safety_priority_level", 10))
