from typing import Dict, Any
from src.reasoning.context.models.context_model import ContextModel

class BuildingClassifier:
    """
    Classifies a project into architectural and risk contexts based on building data.
    """
    TYPES = {
        "hospital": {
            "risk_level": "HIGH",
            "evacuation_priority": "CRITICAL",
            "fire_safety_sensitivity": "HIGH",
            "accessibility_priority": "MANDATORY"
        },
        "residential": {
            "risk_level": "LOW",
            "evacuation_priority": "STANDARD",
            "fire_safety_sensitivity": "MEDIUM",
            "accessibility_priority": "HIGH"
        },
        "commercial": {
            "risk_level": "MEDIUM",
            "evacuation_priority": "HIGH",
            "fire_safety_sensitivity": "HIGH",
            "accessibility_priority": "MANDATORY"
        },
        "mall": {
            "risk_level": "HIGH",
            "evacuation_priority": "HIGH",
            "fire_safety_sensitivity": "HIGH",
            "accessibility_priority": "MANDATORY"
        },
        "educational": {
            "risk_level": "MEDIUM",
            "evacuation_priority": "HIGH",
            "fire_safety_sensitivity": "MEDIUM",
            "accessibility_priority": "MANDATORY"
        }
    }

    @classmethod
    def classify(cls, building_type: str, metadata: Dict[str, Any] = None) -> ContextModel:
        b_type = building_type.lower()
        config = cls.TYPES.get(b_type, cls.TYPES["commercial"])
        
        # Dynamic adjustments based on floors or occupancy
        if metadata:
            floors = metadata.get("floors", 0)
            if floors > 15:
                config["risk_level"] = "HIGH"
                config["evacuation_priority"] = "CRITICAL"
        
        return ContextModel(**config, metadata=metadata or {})
