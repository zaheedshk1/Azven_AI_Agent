from typing import List, Dict, Any, Optional
from src.builder_ai.models.builder_models import ContractorProfile, TradeType
import uuid

class ContractorProfileEngine:
    def create_profile(self, data: Dict[str, Any]) -> ContractorProfile:
        """Creates a semantic contractor profile."""
        return ContractorProfile(
            id=data.get("id", f"CONT_{uuid.uuid4().hex[:6]}"),
            name=data.get("name", "Standard Contractor"),
            specialization=data.get("specialization", [TradeType.CIVIL]),
            experience_years=data.get("experience", 5),
            workforce_scale=data.get("scale", 10),
            reliability_score=data.get("reliability", 0.8),
            location=data.get("location", "GLOBAL")
        )

class SiteZoneSemanticEngine:
    def analyze_zone(self, zone_type: str) -> Dict[str, Any]:
        """Analyzes site zones for execution restrictions."""
        name = zone_type.upper()
        restrictions = []
        if "WET" in name:
            restrictions.append("Mandatory waterproofing before flooring.")
            restrictions.append("Use of moisture-resistant electrical fixtures.")
        if "HIGH_ACCESS" in name:
            restrictions.append("Scaffolding required.")
            
        return {
            "zone": name,
            "restrictions": restrictions,
            "trade_accessibility": "UNRESTRICTED"
        }

class ExecutionMetadataEngine:
    def generate_task_metadata(self, activity: str) -> Dict[str, Any]:
        """Generates execution metadata for specific tasks."""
        return {
            "activity": activity,
            "complexity": "MEDIUM",
            "safety_sensitivity": "NORMAL",
            "inspection_checkpoints": ["START_WORK", "PRE_FINISH", "FINAL_HANDOVER"]
        }
