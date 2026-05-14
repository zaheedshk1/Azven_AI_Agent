from typing import List, Dict, Any
from ..models.visualization_models import LuxuryDesignReport

class LuxuryScoringEngine:
    """
    Generates luxury-quality scoring for interior designs.
    """
    
    def evaluate_luxury(self, elements: List[Dict[str, Any]], style_name: str) -> LuxuryDesignReport:
        findings = []
        
        # 1. Material Sophistication
        premium_mats = ["MARBLE", "VENEER", "BRASS", "GOLD", "VELVET", "SILK"]
        mat_score = 0.4
        found_mats = [e.get("material", "").upper() for e in elements]
        for pm in premium_mats:
            if pm in found_mats:
                mat_score += 0.1
                findings.append(f"Premium material detected: {pm}")
        
        # 2. Lighting Richness
        light_score = 0.5
        lighting_types = [e.get("type", "").upper() for e in elements if e.get("category") == "LIGHTING"]
        if "CHANDELIER" in lighting_types:
            light_score += 0.2
            findings.append("Statement chandelier adds vertical focus.")
        if "COVE" in lighting_types:
            light_score += 0.1
            findings.append("Cove lighting enhances architectural depth.")
            
        # 3. Spatial Openness
        # Simplified: depends on number of elements (clutter vs openness)
        open_score = 1.0 - (len(elements) * 0.02)
        if open_score > 0.8:
            findings.append("Spatial openness maintained.")
        else:
            findings.append("High furniture density might impact luxury perception.")
            
        avg_score = (mat_score + light_score + open_score) / 3
        
        tier = "LOW"
        if avg_score > 0.9: tier = "ULTRA_LUXURY"
        elif avg_score > 0.7: tier = "PREMIUM"
        elif avg_score > 0.5: tier = "GOOD"
        
        return LuxuryDesignReport(
            overall_luxury_tier=tier,
            visual_balance_score=0.85, # Heuristic
            material_sophistication=min(1.0, mat_score),
            lighting_richness=min(1.0, light_score),
            spatial_openness=max(0.0, open_score),
            findings=findings
        )
