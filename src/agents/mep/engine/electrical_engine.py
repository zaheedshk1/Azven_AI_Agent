from typing import List, Dict, Any
from ..models.mep_models import ElectricalAnalysis

class ElectricalEngine:
    """
    Deterministic electrical routing intelligence.
    Analyzes accessibility, paths, and emergency power.
    """
    def analyze(self, data: Dict[str, Any]) -> ElectricalAnalysis:
        elec_rooms = data.get("electrical_rooms", [])
        panels = data.get("panels", [])
        emergency_circuits = data.get("emergency_circuits", [])
        cable_paths = data.get("cable_paths", []) # [{"id": "P1", "length": 50000}] (mm)
        
        # 1. Electrical room accessibility
        # Check if electrical rooms are near corridors or exits (symbolic)
        accessibility = len(elec_rooms) > 0 and data.get("access_compliant", True)
        
        # 2. Excessive cable path reasoning
        avg_path_length = sum(p.get("length", 0) for p in cable_paths) / max(1, len(cable_paths))
        # Threshold: 100m (100000mm) might be excessive for a single panel run in many buildings
        path_efficiency = 1.0 - (min(1.0, avg_path_length / 200000)) 
        
        # 3. Emergency power routing checks
        emergency_routing = all(c.get("has_backup", False) for c in emergency_circuits)
        
        # 4. Service corridor validation
        conflicts = []
        if avg_path_length > 150000:
            conflicts.append("Excessive cable routing detected. Suggest additional sub-panels.")
        
        if not emergency_routing:
            conflicts.append("Incomplete emergency power coverage for critical circuits.")

        return ElectricalAnalysis(
            accessibility=accessibility,
            path_efficiency=path_efficiency,
            emergency_routing=emergency_routing,
            service_conflicts=conflicts
        )
