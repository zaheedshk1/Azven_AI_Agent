from typing import List, Dict, Any
from src.client_ai.requirements.models.requirement_models import ArchitecturalRequirement, RequirementPriority, RequirementCategory

class SpaceInferenceEngine:
    """Infers mandatory and recommended spaces from client data."""

    def infer_spaces(self, profile: Dict[str, Any], intents: List[str]) -> List[ArchitecturalRequirement]:
        """
        Derives spatial requirements.
        """
        requirements = []
        family = profile.get("family", {})
        
        # 1. Mandatory Bedrooms based on family size/structure
        total_members = family.get("total_count", 1)
        bedroom_count = max(1, total_members // 2 + (total_members % 2))
        
        requirements.append(ArchitecturalRequirement(
            id="REQ_SPACE_1",
            category=RequirementCategory.SPATIAL,
            subtype="BEDROOM_COUNT",
            description=f"Minimum {bedroom_count} bedrooms required for family size of {total_members}",
            priority=RequirementPriority.MANDATORY,
            impact={"min_rooms": bedroom_count}
        ))

        # 2. Intent-based spaces
        if "SOCIAL" in intents:
            requirements.append(ArchitecturalRequirement(
                id="REQ_SPACE_SOC_1",
                category=RequirementCategory.SPATIAL,
                subtype="ENTERTAINMENT_ZONE",
                description="Large social gathering space inferred from high social frequency",
                priority=RequirementPriority.HIGH,
                impact={"living_room_size": "LARGE", "formal_dining": True}
            ))
            
        if "PRODUCTIVITY" in intents:
            requirements.append(ArchitecturalRequirement(
                id="REQ_SPACE_PROD_1",
                category=RequirementCategory.SPATIAL,
                subtype="PRIVATE_OFFICE",
                description="Dedicated workspace required for work-from-home lifestyle",
                priority=RequirementPriority.HIGH,
                impact={"acoustic_separation": "HIGH", "private_zone": True}
            ))
            
        if family.get("has_elderly"):
            requirements.append(ArchitecturalRequirement(
                id="REQ_SPACE_ELD_1",
                category=RequirementCategory.SPATIAL,
                subtype="ACCESSIBLE_BEDROOM",
                description="Ground floor or lift-accessible bedroom with barrier-free bathroom",
                priority=RequirementPriority.MANDATORY,
                impact={"accessibility": "MAXIMUM", "door_width": 1000}
            ))

        if "LUXURY" in intents:
            requirements.append(ArchitecturalRequirement(
                id="REQ_LUX_1",
                category=RequirementCategory.MATERIAL,
                subtype="LUXURY_FINISHES",
                description="Premium high-end materials and luxury finishing requirements",
                priority=RequirementPriority.MEDIUM,
                impact={"luxury_score": 1.0, "material_quality": "PREMIUM"}
            ))

        return requirements

class ZoningIntelligenceEngine:
    """Infers zoning strategies (Public vs Private vs Service)."""

    def infer_zoning(self, intents: List[str], privacy_pref: str) -> List[ArchitecturalRequirement]:
        requirements = []
        
        if privacy_pref == "HIGH" or "PRIVACY" in intents:
            requirements.append(ArchitecturalRequirement(
                id="REQ_ZONE_PRIV_1",
                category=RequirementCategory.ZONING,
                subtype="PRIVATE_BUFFERING",
                description="Strong separation required between social and private zones",
                priority=RequirementPriority.HIGH,
                impact={"corridor_buffering": True, "guest_visibility": "MINIMUM"}
            ))
            
        if "SOCIAL" in intents:
            requirements.append(ArchitecturalRequirement(
                id="REQ_ZONE_SOC_1",
                category=RequirementCategory.ZONING,
                subtype="OPEN_PUBLIC_ZONE",
                description="Fluid connectivity between Living, Dining, and Kitchen for social interaction",
                priority=RequirementPriority.MEDIUM,
                impact={"open_planning": True, "spatial_continuity": "HIGH"}
            ))
            
        return requirements
