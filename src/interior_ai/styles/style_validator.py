from typing import List, Dict, Any, Tuple
from ..ontology.style_types import InteriorStyle
from .style_catalog import StyleCatalog
from ..models.theme_models import ThemeValidationReport

class StyleValidator:
    """
    Validates design consistency against a target style.
    """
    
    def __init__(self, catalog: StyleCatalog):
        self.catalog = catalog

    def validate_consistency(self, style_target: InteriorStyle, elements: List[Dict[str, Any]]) -> ThemeValidationReport:
        style_def = self.catalog.get_style(style_target)
        if not style_def:
            return ThemeValidationReport(is_consistent=False, consistency_score=0.0, violations=["Invalid style target"])
            
        violations = []
        suggestions = []
        consistency_score = 1.0
        
        for element in elements:
            # Check material compatibility
            material = element.get("material", "").upper()
            if material:
                compatible = False
                for pref_mat in style_def.preferred_materials:
                    if pref_mat.upper() in material:
                        compatible = True
                        break
                
                if not compatible:
                    violations.append(f"Material conflict: {material} is not typical for {style_def.name}")
                    suggestions.append(f"Consider using {', '.join(style_def.preferred_materials[:2])} instead")
                    consistency_score -= 0.1

        # Check for style-specific conflicts
        if style_target == InteriorStyle.MINIMALIST:
            if len(elements) > 10: # Symbolic threshold for "clutter"
                violations.append("Excessive clutter detected for Minimalist theme")
                consistency_score -= 0.2
                
        if style_target == InteriorStyle.SCANDINAVIAN:
            if any(e.get("material", "").upper() == "CHROME" for e in elements):
                violations.append("Industrial chrome conflicts with warm Scandinavian theme")
                consistency_score -= 0.1

        return ThemeValidationReport(
            is_consistent=consistency_score > 0.7,
            consistency_score=max(0.0, consistency_score),
            violations=violations,
            suggestions=suggestions
        )
