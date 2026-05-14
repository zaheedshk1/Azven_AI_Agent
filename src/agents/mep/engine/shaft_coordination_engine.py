from typing import List, Dict, Any
from ..models.mep_models import ShaftConflict

class ShaftCoordinationEngine:
    """
    Analyzes vertical shaft continuity and service overlap.
    """
    def analyze(self, data: Dict[str, Any]) -> List[ShaftConflict]:
        shafts = data.get("shaft_data", []) # [{"id": "S1", "services": ["HVAC", "PLUMBING"], "is_continuous": True}]
        conflicts = []
        
        for shaft in shafts:
            # 1. Vertical shaft continuity
            if not shaft.get("is_continuous", True):
                conflicts.append(ShaftConflict(
                    shaft_id=shaft["id"],
                    conflict_type="CONTINUITY_BREAK",
                    involved_services=shaft["services"],
                    severity="HIGH"
                ))
            
            # 2. MEP service overlap detection (Incompatible services)
            services = shaft.get("services", [])
            if "ELECTRICAL" in services and "PLUMBING" in services:
                conflicts.append(ShaftConflict(
                    shaft_id=shaft["id"],
                    conflict_type="SERVICE_INCOMPATIBILITY",
                    involved_services=["ELECTRICAL", "PLUMBING"],
                    severity="MEDIUM" # Warning: Risk of water leaks near power
                ))

        return conflicts
