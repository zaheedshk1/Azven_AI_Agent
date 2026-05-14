from typing import List, Dict, Any
from ..models.visualization_models import PresentationSummary

class PresentationGenerator:
    """
    Builds AI-assisted presentation summaries for clients.
    """
    
    def generate_summary(self, project_id: str, analysis_data: Dict[str, Any]) -> PresentationSummary:
        return PresentationSummary(
            project_id=project_id,
            room_summaries=[{
                "room": analysis_data.get("room_type", "General Space"),
                "highlights": analysis_data["client_story"]["narrative_points"]
            }],
            style_overview=analysis_data["moodboard"],
            material_palette=analysis_data["moodboard"]["material_tags"],
            luxury_insights=analysis_data["luxury_report"]["findings"]
        )
