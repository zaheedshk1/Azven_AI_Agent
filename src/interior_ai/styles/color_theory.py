from typing import List, Dict, Any, Tuple
from ..models.theme_models import ColorHarmony

class ColorTheoryEngine:
    """
    Symbolic color theory engine for interior design harmony.
    """
    
    def __init__(self):
        self.luxury_combinations = [
            ("#FFFFFF", "#D4AF37"), # White + Gold
            ("#1A1A1A", "#C0C0C0"), # Black + Silver
            ("#F5F5DC", "#8B4513"), # Beige + Wood (Saddle Brown)
            ("#000080", "#C0C0C0"), # Navy + Silver
            ("#4B0082", "#D4AF37"), # Indigo + Gold
        ]

    def check_harmony(self, colors: List[str]) -> ColorHarmony:
        """
        Symbolic check for color harmony.
        """
        if not colors:
            return ColorHarmony(base_color="", colors=[], is_balanced=False, harmony_type="NONE", score=0.0)
        
        base = colors[0]
        # In a real system, we'd use HSL conversion and math.
        # Here we use symbolic rules.
        
        is_balanced = True
        harmony_type = "UNKNOWN"
        score = 0.8
        
        if len(colors) == 1:
            harmony_type = "MONOCHROMATIC"
            score = 1.0
        elif len(colors) == 2:
            if tuple(colors[:2]) in self.luxury_combinations or tuple(reversed(colors[:2])) in self.luxury_combinations:
                harmony_type = "LUXURY_PAIR"
                score = 0.95
            else:
                harmony_type = "ANALOGOUS"
        
        # Conflict detection
        if "#00FF00" in colors and "#FF00FF" in colors: # Neon clash
            is_balanced = False
            score = 0.2
            
        return ColorHarmony(
            base_color=base,
            colors=colors,
            is_balanced=is_balanced,
            harmony_type=harmony_type,
            score=score
        )

    def suggest_palette(self, style_name: str) -> List[str]:
        palettes = {
            "LUXURY": ["#FFFFFF", "#F5F5F5", "#D4AF37", "#1A1A1A"],
            "MINIMALIST": ["#FFFFFF", "#E0E0E0", "#212121"],
            "SCANDINAVIAN": ["#FFFFFF", "#F0F0F0", "#D9E2EC", "#F2994A"],
            "INDUSTRIAL": ["#4E4E4E", "#2C2C2C", "#A0522D", "#808080"],
            "CONTEMPORARY": ["#F7F7F7", "#EBEBEB", "#D1D1D1", "#FF5733"],
            "TRADITIONAL": ["#FFFDD0", "#E1D9D1", "#DAA520", "#800000"]
        }
        return palettes.get(style_name, ["#FFFFFF", "#808080"])

    def is_luxury_combination(self, color1: str, color2: str) -> bool:
        pair = (color1.upper(), color2.upper())
        rev_pair = (color2.upper(), color1.upper())
        return pair in self.luxury_combinations or rev_pair in self.luxury_combinations
