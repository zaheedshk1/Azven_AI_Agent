from typing import List, Dict, Any
from ..models.visualization_models import MaterialPairing

class MaterialPaletteEngine:
    """
    Intelligent material pairing system for interior design presentations.
    """
    
    def evaluate_pairings(self, selected_materials: List[str]) -> List[MaterialPairing]:
        pairings = []
        if len(selected_materials) < 2:
            return []
            
        # Symbolic pairing rules
        rules = [
            ("Marble", "Veneer", 0.95, "PREMIUM", "The warmth of veneer perfectly balances the cool sophistication of marble."),
            ("Wood", "Concrete", 0.85, "GOOD", "Natural wood textures soften the industrial raw feel of concrete."),
            ("Brass", "Marble", 0.98, "ULTRA_LUXURY", "Metallic brass accents elevate marble surfaces to a luxury tier."),
            ("Glass", "Steel", 0.90, "GOOD", "Clean and modern pairing for minimalist and contemporary styles."),
            ("Velvet", "Brass", 0.92, "PREMIUM", "Textural contrast between soft velvet and hard metal creates a rich sensory experience.")
        ]
        
        for mat_a in selected_materials:
            for mat_b in selected_materials:
                if mat_a == mat_b: continue
                
                # Check for a match in rules
                for r_a, r_b, score, tier, reason in rules:
                    if (r_a.lower() in mat_a.lower() and r_b.lower() in mat_b.lower()) or \
                       (r_b.lower() in mat_a.lower() and r_a.lower() in mat_b.lower()):
                        pairings.append(MaterialPairing(
                            material_a=mat_a,
                            material_b=mat_b,
                            harmony_score=score,
                            luxury_level=tier,
                            compatibility_reasoning=reason
                        ))
                        break
        
        return pairings

    def get_suggested_palette(self, style_name: str) -> List[str]:
        palettes = {
            "LUXURY": ["Statuary Marble", "Smoked Walnut Veneer", "Brushed Brass", "Navy Velvet"],
            "MINIMALIST": ["White Oak", "Polished Concrete", "Frosted Glass", "Matte Black Steel"],
            "SCANDINAVIAN": ["Light Ash", "Grey Wool", "Linen White", "Cork"],
            "INDUSTRIAL": ["Red Brick", "Aged Iron", "Reclaimed Pine", "Tan Leather"]
        }
        return palettes.get(style_name.upper(), ["Standard Wood", "Neutral Fabric"])
