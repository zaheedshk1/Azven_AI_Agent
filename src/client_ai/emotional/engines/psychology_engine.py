from typing import List, Dict, Any, Optional
from ..models.emotional_models import SpatialPsychologyRule

class SpatialPsychologyEngine:
    def __init__(self):
        self.rules = [
            {
                "id": "PSY_001",
                "principle": "Prospect and Refuge",
                "condition": "large_open_space",
                "impact": 0.8,
                "observation": "Large open zones provide 'prospect' (visibility), but need 'refuge' (intimate corners) to avoid exposure anxiety."
            },
            {
                "id": "PSY_002",
                "principle": "Compression and Release",
                "condition": "narrow_foyer_to_large_living",
                "impact": 0.9,
                "observation": "Transition from narrow to wide space creates a psychological 'wow' factor and sense of relief."
            },
            {
                "id": "PSY_003",
                "principle": "Visual Symmetry",
                "condition": "balanced_layout",
                "impact": 0.7,
                "observation": "Symmetrical arrangements promote a sense of order, stability, and premium quality."
            },
            {
                "id": "PSY_004",
                "principle": "Acoustic Seclusion",
                "condition": "isolated_nook",
                "impact": 0.6,
                "observation": "Semi-enclosed nooks provide emotional safety and focus."
            }
        ]

    def analyze_perception(self, spatial_data: Dict[str, Any]) -> List[SpatialPsychologyRule]:
        report = []
        
        # 1. Check for Narrow Corridors (Stress)
        min_width = spatial_data.get("min_corridor_width", 1200)
        if min_width < 1000:
            report.append(SpatialPsychologyRule(
                id="PSY_ERR_01",
                principle="Spatial Anxiety",
                observation="Narrow corridors (<1000mm) can induce a 'claustrophobic' response in some users.",
                impact_score=-0.6,
                mitigation="Increase width to 1200mm or add mirrors/bright lighting to increase perceived width."
            ))
            
        # 2. Check for Overcrowding
        density = spatial_data.get("furniture_density", 0)
        if density > 7:
             report.append(SpatialPsychologyRule(
                id="PSY_ERR_02",
                principle="Visual Clutter",
                observation="High object density leads to cognitive load and reduces calmness.",
                impact_score=-0.7,
                mitigation="Consolidate storage; use hidden cabinetry."
            ))
             
        # 3. Apply Positive Principles
        if spatial_data.get("has_focal_point", False):
            report.append(SpatialPsychologyRule(
                id="PSY_POS_01",
                principle="Visual Anchor",
                observation="A clear focal point reduces visual search stress and creates a sense of purpose.",
                impact_score=0.8
            ))
            
        return report
