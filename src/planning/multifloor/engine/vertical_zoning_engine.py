from typing import List, Dict, Any
from src.planning.multifloor.models.floor_model import TowerModel, Floor

class VerticalZoningEngine:
    """
    Analyzes vertical stacking logic and zoning transitions.
    """
    
    def analyze_zoning(self, tower: TowerModel) -> Dict[str, Any]:
        violations = []
        floors = sorted(tower.floors, key=lambda x: x.level)
        
        # Privacy transitions: PUBLIC -> PRIVATE
        # Rule: Private floors should not be directly below high-public floors without transition (optional but good)
        # More critical: Service floors should be accessible but not disrupt public flow.
        
        for i in range(len(floors) - 1):
            current = floors[i]
            above = floors[i+1]
            
            if current.zone_type == "PRIVATE" and above.zone_type == "PUBLIC":
                violations.append({
                    "type": "VERTICAL_ZONING_DISRUPTION",
                    "severity": "MEDIUM",
                    "floors": [current.level, above.level],
                    "reason": f"Public floor ({above.level}) situated directly above Private floor ({current.level}) may cause noise/privacy issues."
                })
                
            if current.zone_type == "SERVICE" and above.zone_type == "PUBLIC":
                # This is common (basement service), so maybe not a violation unless specified.
                pass
                
        return {
            "score": 1.0 - (len(violations) * 0.1),
            "violations": violations
        }
