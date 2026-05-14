from typing import List, Dict, Any

class LuxuryDesignHeuristics:
    """
    Symbolic luxury intelligence for high-end interior design.
    """
    
    def get_luxury_heuristics(self) -> List[str]:
        return [
            "Layered lighting (Ambient + Task + Accent)",
            "Focal wall creation using premium materials (Veneer/Stone)",
            "Symmetry emphasis in furniture layout",
            "Premium material hierarchy (Gold/Brass accents)",
            "Ceiling depth balance with cove lighting",
            "Visual openness and circulation flow",
            "Proportion harmony (Furniture scale vs Room size)"
        ]

    def evaluate_luxury_score(self, elements: List[Dict[str, Any]]) -> float:
        """
        Symbolic luxury score calculation based on present elements.
        """
        if not elements:
            return 0.0
        
        score = 0.5 # Base score
        
        # Check for premium materials
        premium_materials = ["MARBLE", "VENEER", "BRASS", "GOLD", "VELVET", "SILK"]
        materials_present = [e.get("material", "").upper() for e in elements]
        
        for mat in premium_materials:
            if mat in materials_present:
                score += 0.1
                
        # Check for layered lighting
        lighting_types = [e.get("type", "").upper() for e in elements if e.get("category") == "LIGHTING"]
        if "CHANDELIER" in lighting_types:
            score += 0.1
        if "COVE" in lighting_types:
            score += 0.1
            
        return min(1.0, score)
