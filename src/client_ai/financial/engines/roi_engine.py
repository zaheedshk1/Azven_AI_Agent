from typing import List, Dict, Any
from ..models.financial_models import ROIScore, BudgetTier

class ROIRecommendationEngine:
    def __init__(self):
        pass

    def analyze_roi(self, tier: BudgetTier, selected_items: List[str]) -> List[ROIScore]:
        """
        Analyzes the ROI of selected items based on budget tier.
        """
        roi_scores = []
        
        # Rule: Modular storage is always high ROI
        if any("wardrobe" in item.lower() or "kitchen" in item.lower() for item in selected_items):
            roi_scores.append(ROIScore(
                item_name="Modular Storage",
                score=0.9,
                value_gain="High functional value and resale appeal",
                maintenance_impact="Low - durable finishes recommended",
                long_term_value="Excellent - stays relevant for 10+ years"
            ))
            
        # Rule: Lighting is high ROI for perceived value
        if any("lighting" in item.lower() for item in selected_items):
            roi_scores.append(ROIScore(
                item_name="Layered Lighting",
                score=0.85,
                value_gain="High impact on space perception",
                maintenance_impact="Moderate - LED longevity",
                long_term_value="Very Good - easy to update"
            ))
            
        # Rule: Hidden expensive finishes are low ROI
        if any("imported plaster" in item.lower() or "hidden marble" in item.lower() for item in selected_items):
             roi_scores.append(ROIScore(
                item_name="Premium Hidden Finishes",
                score=0.3,
                value_gain="Low - not visible to users/guests",
                maintenance_impact="High - specific repair needs",
                long_term_value="Poor - high cost for zero visual gain"
            ))
             
        return roi_scores
