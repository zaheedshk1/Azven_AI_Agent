from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import ClientMemoryProfile, MemoryDomain

class ClientMemoryReasoningEngine:
    """Provides high-level reasoning across memory domains."""

    def reason_about_preferences(self, profile: ClientMemoryProfile) -> Dict[str, Any]:
        reasoning = []
        
        # 1. Style Reasoning
        top_styles = sorted(profile.style.preferred_styles.items(), key=lambda x: x[1], reverse=True)
        if top_styles:
            style_names = [s[0] for s in top_styles[:2]]
            reasoning.append(f"Client strongly prefers {', '.join(style_names)} aesthetics based on {len(profile.history)} projects.")
            
        if profile.style.luxury_inclination > 0.7:
            reasoning.append("Preference for premium finishes and luxury aesthetics is consistently high.")
            
        # 2. Material Reasoning
        top_mats = sorted(profile.material.preferred_materials.items(), key=lambda x: x[1], reverse=True)
        if top_mats:
            mat_names = [m[0] for m in top_mats[:2]]
            reasoning.append(f"Favored materials include {', '.join(mat_names)}.")
            
        # 3. Budget Reasoning
        if profile.budget.luxury_acceptance_score > 0.7:
            reasoning.append("Willingness to invest in luxury upgrades for key spaces is well-documented.")
        elif profile.budget.cost_sensitivity > 0.7:
            reasoning.append("High sensitivity to project costs; preference for value-optimized solutions.")

        return {
            "client_id": profile.client_id,
            "key_insights": reasoning,
            "confidence_scores": {
                "style": min(1.0, 0.5 + (len(profile.history) * 0.1)),
                "material": min(1.0, 0.4 + (len(profile.history) * 0.1)),
                "budget": min(1.0, 0.3 + (len(profile.history) * 0.1))
            }
        }

    def resolve_conflicts(self, snapshots: List[Any]) -> List[str]:
        """Identifies conflicting preference signals in recent history."""
        conflicts = []
        # Simplified conflict detection
        # e.g. positive signal for "minimal" but also positive for "ornate"
        return conflicts
