from typing import List, Dict, Any
from src.client_ai.spatial.models.spatial_requirement_models import SpatialZoneType, SpatialZoningPlan, TransitionSpaceRequirement

class LifestyleZoningEngine:
    """Infers zoning hierarchy and separation requirements."""

    def infer_zoning(self, profile: Dict[str, Any], intents: List[str]) -> SpatialZoningPlan:
        zones = {
            SpatialZoneType.PUBLIC: ["FOYER", "LIVING_ROOM", "GUEST_TOILET"],
            SpatialZoneType.SEMI_PRIVATE: ["DINING", "KITCHEN", "FAMILY_ROOM"],
            SpatialZoneType.PRIVATE: ["BEDROOMS", "MASTER_SUITE", "PRIVATE_TOILETS"]
        }
        
        hierarchy = [SpatialZoneType.PUBLIC, SpatialZoneType.SEMI_PRIVATE, SpatialZoneType.PRIVATE]
        separation = []
        
        privacy_pref = profile.get("privacy_preference", "MODERATE")
        if privacy_pref == "HIGH":
            separation.append({
                "from": SpatialZoneType.PUBLIC, 
                "to": SpatialZoneType.PRIVATE, 
                "method": "CORRIDOR_BUFFER", 
                "intensity": "MAXIMUM"
            })
            
        if any("SOCIAL" in i for i in intents):
            zones[SpatialZoneType.SOCIAL] = ["ENTERTAINMENT_LOUNGE", "DINING"]
            hierarchy.insert(1, SpatialZoneType.SOCIAL)
            
        if any("PRODUCTIVITY" in i or "WORK" in i for i in intents):
            zones[SpatialZoneType.WORK] = ["OFFICE"]
            separation.append({
                "from": SpatialZoneType.SOCIAL, 
                "to": SpatialZoneType.WORK, 
                "method": "ACOUSTIC_SEPARATION", 
                "intensity": "HIGH"
            })

        return SpatialZoningPlan(
            zones=zones,
            hierarchy=hierarchy,
            separation_requirements=separation
        )

    def infer_transition_spaces(self, zoning: SpatialZoningPlan) -> List[TransitionSpaceRequirement]:
        """Infers corridors and foyers based on zoning and separation."""
        spaces = []
        
        # 1. Main entry foyer
        spaces.append(TransitionSpaceRequirement(
            type="FOYER",
            connecting_zones=[SpatialZoneType.PUBLIC],
            min_width_m=1.5,
            recommended_width_m=2.4,
            reason="Main formal entry transition"
        ))

        # 2. Corridors for separation
        for sep in zoning.separation_requirements:
            if sep["method"] == "CORRIDOR_BUFFER":
                spaces.append(TransitionSpaceRequirement(
                    type="CORRIDOR",
                    connecting_zones=[sep["from"], sep["to"]],
                    min_width_m=1.2,
                    recommended_width_m=1.5,
                    reason=f"Privacy buffer between {sep['from']} and {sep['to']}"
                ))

        return spaces

class CirculationPreferenceEngine:
    """Models preferred circulation patterns based on lifestyle."""

    def infer_circulation(self, intents: List[str], family: Dict[str, Any]) -> Dict[str, Any]:
        pref_type = "DIRECT"
        accessibility_needs = []
        
        # Better intent matching
        is_luxury = any("LUXURY" in i for i in intents)
        is_social = any("SOCIAL" in i for i in intents)

        if family.get("has_elderly"):
            pref_type = "DIRECT"
            accessibility_needs.append("WIDE_CORRIDORS")
            accessibility_needs.append("BARRIER_FREE")
            
        if is_luxury:
            pref_type = "LAYERED"
            
        return {
            "type": pref_type,
            "accessibility_needs": accessibility_needs,
            "formal_entry": is_luxury or is_social,
            "priority_routes": self._get_priority_routes(intents, family)
        }

    def _get_priority_routes(self, intents: List[str], family: Dict[str, Any]) -> List[Dict[str, str]]:
        routes = []
        if any("SOCIAL" in i for i in intents):
            routes.append({"from": "ENTRY", "to": "GUEST_LOUNGE", "importance": "HIGH"})
        if family.get("has_elderly"):
            routes.append({"from": "BEDROOM", "to": "DINING", "importance": "CRITICAL"})
        return routes
