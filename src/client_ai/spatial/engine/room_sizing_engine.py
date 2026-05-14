from typing import List, Dict, Any
from src.client_ai.spatial.models.spatial_requirement_models import RoomSpatialRequirement, SpatialZoneType, WorkflowPlan

class RoomSizingEngine:
    """Generates intelligent sizing recommendations based on lifestyle and family."""

    BASE_SIZES = {
        "MASTER_BEDROOM": 15.0,
        "BEDROOM": 12.0,
        "LIVING_ROOM": 20.0,
        "DINING": 12.0,
        "KITCHEN": 10.0,
        "OFFICE": 9.0
    }

    def calculate_sizes(self, profile: Dict[str, Any], intents: List[str]) -> List[RoomSpatialRequirement]:
        requirements = []
        family_size = profile.get("family", {}).get("total_count", 2)
        
        # Better intent matching
        is_social = any("SOCIAL" in i for i in intents)
        is_productivity = any("PRODUCTIVITY" in i or "WORK" in i for i in intents)
        is_luxury = any("LUXURY" in i for i in intents)

        # 1. Living Room Sizing
        living_size = self.BASE_SIZES["LIVING_ROOM"]
        living_reasons = ["Base residential standard"]
        if is_social or family_size > 4:
            living_size *= 1.5
            living_reasons.append(f"Expanded for social lifestyle and family size ({family_size})")
        if is_luxury:
            living_size += 10.0
            living_reasons.append("Additional luxury social space allowance")
        
        requirements.append(RoomSpatialRequirement(
            room_type="LIVING_ROOM",
            min_area_sqm=20.0,
            recommended_area_sqm=living_size,
            zone=SpatialZoneType.SOCIAL,
            priority="HIGH",
            reasoning=living_reasons
        ))

        # 2. Kitchen Sizing
        kitchen_size = self.BASE_SIZES["KITCHEN"]
        kitchen_reasons = ["Standard modular kitchen base"]
        if family_size > 4:
            kitchen_size += 4.0
            kitchen_reasons.append("Increased capacity for larger family")
        
        requirements.append(RoomSpatialRequirement(
            room_type="KITCHEN",
            min_area_sqm=8.0,
            recommended_area_sqm=kitchen_size,
            zone=SpatialZoneType.SERVICE,
            priority="MEDIUM",
            reasoning=kitchen_reasons
        ))

        # 3. Office Sizing
        if is_productivity:
            requirements.append(RoomSpatialRequirement(
                room_type="OFFICE",
                min_area_sqm=9.0,
                recommended_area_sqm=12.0,
                zone=SpatialZoneType.WORK,
                priority="HIGH",
                reasoning=["Dedicated workspace for work-from-home focus"]
            ))

        return requirements

    def infer_workflows(self, intents: List[str], profile: Dict[str, Any]) -> List[WorkflowPlan]:
        """Infers specific spatial workflows."""
        workflows = []
        
        # 1. Kitchen Triangle
        workflows.append(WorkflowPlan(
            name="KITCHEN_TRIANGLE",
            rooms=["KITCHEN"],
            description="Efficient sink-range-fridge relationship for meal preparation",
            efficiency_target="HIGH"
        ))

        # 2. Guest Flow
        if any("SOCIAL" in i for i in intents):
            workflows.append(WorkflowPlan(
                name="GUEST_FLOW",
                rooms=["FOYER", "LIVING_ROOM", "GUEST_TOILET"],
                description="Direct and formal path for guest entertainment",
                efficiency_target="HIGH"
            ))

        # 3. Work Focus
        if any("PRODUCTIVITY" in i or "WORK" in i for i in intents):
            workflows.append(WorkflowPlan(
                name="WORK_POD",
                rooms=["OFFICE", "ACOUSTIC_POD"],
                description="Concentrated work zone with noise isolation",
                efficiency_target="HIGH"
            ))

        return workflows

class AdjacencyEngine:
    """Infers room relationships and adjacency preferences."""

    def infer_adjacencies(self, intents: List[str], family: Dict[str, Any]) -> List[Dict[str, Any]]:
        adjacencies = [
            {"room_a": "KITCHEN", "room_b": "DINING", "strength": "MANDATORY", "reason": "Functional meal service workflow"},
            {"room_a": "LIVING", "room_b": "DINING", "strength": "PREFERRED", "reason": "Social continuity"}
        ]
        
        # Better intent matching
        is_social = any("SOCIAL" in i for i in intents)

        if family.get("has_elderly"):
            adjacencies.append({
                "room_a": "ELDERLY_BEDROOM", 
                "room_b": "PUBLIC_TOILET", 
                "strength": "MANDATORY", 
                "reason": "Accessibility and ease of use for elderly members"
            })
            
        if is_social:
            adjacencies.append({
                "room_a": "GUEST_LOUNGE", 
                "room_b": "FOYER", 
                "strength": "PREFERRED", 
                "reason": "Immediate guest access from entry"
            })
            
        return adjacencies
