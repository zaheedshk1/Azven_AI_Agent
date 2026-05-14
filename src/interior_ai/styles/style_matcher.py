from typing import List, Dict, Any
from ..ontology.style_types import InteriorStyle
from .style_catalog import StyleCatalog

class StyleMatcher:
    """
    Engine to match existing designs to styles.
    """
    
    def __init__(self, catalog: StyleCatalog):
        self.catalog = catalog

    def match_style(self, elements: List[Dict[str, Any]]) -> Dict[InteriorStyle, float]:
        """
        Symbolically match a list of elements to known styles.
        """
        scores = {style: 0.0 for style in self.catalog.list_styles()}
        
        if not elements:
            return scores
            
        for element in elements:
            material = element.get("material", "").upper()
            color = element.get("color", "").upper()
            category = element.get("category", "").upper()
            
            for style_type, style_def in self.catalog.styles.items():
                # Material match
                if any(mat.upper() in material for mat in style_def.preferred_materials):
                    scores[style_type] += 0.2
                    
                # Color match
                if color in style_def.primary_palette or color in style_def.accent_palette:
                    scores[style_type] += 0.1
                    
        # Normalize scores
        total = sum(scores.values())
        if total > 0:
            scores = {s: v / total for s, v in scores.items()}
            
        return scores

    def find_best_match(self, elements: List[Dict[str, Any]]) -> InteriorStyle:
        scores = self.match_style(elements)
        return max(scores, key=scores.get)
