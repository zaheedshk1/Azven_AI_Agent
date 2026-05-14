import time
from typing import List, Dict, Any, Optional
from .moodboard_engine import MoodboardEngine
from .material_palette_engine import MaterialPaletteEngine
from .lighting_scene_engine import LightingSceneEngine
from .render_guidance_engine import RenderGuidanceEngine
from .luxury_scoring_engine import LuxuryScoringEngine
from .storytelling_engine import StorytellingEngine
from ..models.visualization_models import PresentationTrace, MoodboardDefinition, LuxuryDesignReport, RenderGuidance, ClientStory
from ..ontology.style_types import InteriorStyle

class InteriorVisualizationOrchestrator:
    """
    Central orchestrator for Interior AI Visualization & Presentation Intelligence.
    """
    
    def __init__(self):
        self.moodboard = MoodboardEngine()
        self.materials = MaterialPaletteEngine()
        self.lighting = LightingSceneEngine()
        self.render = RenderGuidanceEngine()
        self.luxury = LuxuryScoringEngine()
        self.story = StorytellingEngine()
        self.traces: List[PresentationTrace] = []

    def analyze_presentation(self, room_type: str, style_name: str, elements: List[Dict[str, Any]]) -> Dict[str, Any]:
        start_time = time.time()
        
        style_enum = self._parse_style(style_name)
        
        # 1. Generate Moodboard
        mb = self.moodboard.generate_moodboard(style_enum)
        
        # 2. Material Evaluation
        selected_mats = [e.get("material") for e in elements if e.get("material")]
        pairings = self.materials.evaluate_pairings(selected_mats)
        
        # 3. Lighting Scenes
        scenes = self.lighting.generate_lighting_scenes(room_type, style_name)
        
        # 4. Luxury Scoring
        luxury_report = self.luxury.evaluate_luxury(elements, style_name)
        
        # 5. Render Guidance
        guidance = self.render.generate_guidance(elements, room_type)
        
        # 6. Client Storytelling
        narrative = self.story.generate_story(room_type, style_name, elements)
        
        result = {
            "moodboard": mb.model_dump(),
            "material_pairings": [p.model_dump() for p in pairings],
            "lighting_scenes": [s.model_dump() for s in scenes],
            "luxury_report": luxury_report.model_dump(),
            "render_guidance": guidance.model_dump(),
            "client_story": narrative.model_dump(),
            "timestamp": time.time()
        }
        
        # Record Trace
        duration_ms = (time.time() - start_time) * 1000
        self.traces.append(PresentationTrace(
            operation="VISUALIZATION_ANALYZE",
            logic_steps=[
                f"Generated moodboard for {style_name}",
                f"Evaluated {len(pairings)} material pairings",
                f"Calculated luxury tier: {luxury_report.overall_luxury_tier}"
            ],
            impact_score=0.9
        ))
        
        return result

    def _parse_style(self, style_name: str) -> InteriorStyle:
        try:
            return InteriorStyle(style_name.upper())
        except ValueError:
            return InteriorStyle.LUXURY
