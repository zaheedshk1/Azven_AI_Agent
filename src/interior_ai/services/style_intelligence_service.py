from typing import List, Dict, Any, Optional
from ..ontology.style_types import InteriorStyle
from ..styles.style_catalog import StyleCatalog
from ..styles.material_library import MaterialLibrary
from ..styles.color_theory import ColorTheoryEngine
from ..styles.lighting_styles import LightingStyleEngine
from ..styles.ceiling_styles import CeilingStyleEngine
from ..styles.luxury_rules import LuxuryDesignHeuristics
from ..styles.style_matcher import StyleMatcher
from ..styles.style_validator import StyleValidator
from ..styles.mood_engine import MoodEngine
from ..styles.style_trace import StyleTraceEngine
from ..models.theme_models import ThemeValidationReport, ThemeDefinition

class StyleIntelligenceService:
    """
    Orchestrator for Interior Style & Theme Intelligence.
    """
    
    def __init__(self):
        self.catalog = StyleCatalog()
        self.materials = MaterialLibrary()
        self.colors = ColorTheoryEngine()
        self.lighting = LightingStyleEngine()
        self.ceiling = CeilingStyleEngine()
        self.luxury = LuxuryDesignHeuristics()
        self.matcher = StyleMatcher(self.catalog)
        self.validator = StyleValidator(self.catalog)
        self.mood = MoodEngine()
        self.trace = StyleTraceEngine()

    def analyze_style(self, elements: List[Dict[str, Any]]) -> Dict[str, Any]:
        best_match = self.matcher.find_best_match(elements)
        scores = self.matcher.match_style(elements)
        detected_mood = self.mood.infer_mood(elements)
        luxury_score = self.luxury.evaluate_luxury_score(elements)
        
        return {
            "best_match": best_match,
            "style_scores": scores,
            "detected_mood": detected_mood,
            "luxury_score": luxury_score,
            "trace": self.trace.generate_trace(
                operation="STYLE_ANALYSIS",
                style_context=best_match,
                logic_steps=[
                    f"Matched elements against {len(self.catalog.list_styles())} styles",
                    f"Detected {detected_mood} ambiance",
                    f"Calculated luxury score of {luxury_score}"
                ]
            )
        }

    def validate_theme(self, style_target: InteriorStyle, elements: List[Dict[str, Any]]) -> ThemeValidationReport:
        report = self.validator.validate_consistency(style_target, elements)
        report.trace = self.trace.generate_trace(
            operation="THEME_VALIDATION",
            style_context=style_target,
            logic_steps=[
                f"Validating against {style_target} design language",
                f"Checked {len(elements)} elements for compatibility",
                f"Consistency score: {report.consistency_score}"
            ]
        ).dict()
        return report

    def get_recommendations(self, room_type: str, style_target: InteriorStyle) -> Dict[str, Any]:
        style_def = self.catalog.get_style(style_target)
        lighting_rec = self.lighting.get_room_lighting_recommendation(room_type, style_target.value)
        ceiling_rec = self.ceiling.get_ceiling_recommendation(room_type, style_target.value)
        
        return {
            "style_target": style_target,
            "primary_palette": style_def.primary_palette if style_def else [],
            "preferred_materials": style_def.preferred_materials if style_def else [],
            "lighting": lighting_rec,
            "ceiling": ceiling_rec,
            "luxury_heuristics": self.luxury.get_luxury_heuristics(),
            "trace": self.trace.generate_trace(
                operation="STYLE_RECOMMENDATION",
                style_context=style_target,
                logic_steps=[
                    f"Fetched design language for {style_target}",
                    f"Generated lighting recommendations for {room_type}",
                    f"Generated ceiling recommendations for {room_type}"
                ]
            )
        }

    def get_material_pairing(self, material_id: str) -> Dict[str, Any]:
        mat = self.materials.get_material(material_id)
        if not mat:
            return {"error": "Material not found"}
            
        return {
            "material": mat,
            "compatible_styles": mat.compatible_styles,
            "pairing_logic": f"Material {mat.name} pairs well with {', '.join(mat.compatible_styles)} themes due to its {mat.properties.texture} texture."
        }

    def get_style_catalog(self) -> List[Dict[str, Any]]:
        return [style.dict() for style in self.catalog.styles.values()]
