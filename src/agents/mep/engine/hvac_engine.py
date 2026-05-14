from typing import List, Dict, Any
from ..models.mep_models import HVACAnalysis

class HVACEngine:
    """
    Deterministic HVAC coordination intelligence.
    Analyzes zones, continuity, and adjacency.
    """
    def analyze(self, data: Dict[str, Any]) -> HVACAnalysis:
        zones = data.get("zones", [])
        connections = data.get("connections", [])
        mechanical_rooms = data.get("mechanical_rooms", [])
        
        # 1. Detect disconnected ventilation zones
        connected_zones = set()
        for conn in connections:
            connected_zones.add(conn.get("from"))
            connected_zones.add(conn.get("to"))
            
        dead_zones = [z for z in zones if z not in connected_zones]
        
        # 2. Validate ventilation continuity
        continuity = len(dead_zones) == 0 and len(zones) > 0
        
        # 3. Validate mechanical room adjacency
        conflicts = []
        if not mechanical_rooms:
            conflicts.append("No mechanical rooms defined for HVAC system.")
        else:
            # Symbolic check: Are primary zones linked to mechanical rooms?
            linked_to_mech = any(
                conn.get("from") in mechanical_rooms or conn.get("to") in mechanical_rooms 
                for conn in connections
            )
            if not linked_to_mech:
                conflicts.append("Primary ventilation loop disconnected from mechanical rooms.")

        return HVACAnalysis(
            continuity=continuity,
            zones_covered=list(connected_zones),
            dead_zones=dead_zones,
            conflicts=conflicts
        )
