from typing import List, Dict, Any
from src.reasoning.context.models.context_model import ContextModel

class OccupancyReasoner:
    """
    Interprets occupancy impact within a specific building context.
    """
    @staticmethod
    def reason_occupancy(occupancy: int, context: ContextModel) -> Dict[str, Any]:
        impact = {
            "load_category": "LOW",
            "evacuation_impact": "LOW",
            "reasoning": []
        }

        if occupancy > 500:
            impact["load_category"] = "HIGH"
            impact["evacuation_impact"] = "CRITICAL"
            impact["reasoning"].append("Extreme occupancy load triggers high-volume egress requirements.")
        elif occupancy > 100:
            impact["load_category"] = "MODERATE"
            impact["evacuation_impact"] = "HIGH"
            impact["reasoning"].append("Moderate occupancy requires enhanced circulation paths.")
        else:
            impact["reasoning"].append("Standard occupancy levels applied.")

        # Contextual adjustment
        if context.risk_level == "HIGH":
            impact["evacuation_impact"] = "CRITICAL"
            impact["reasoning"].append("High-risk building type elevates evacuation importance regardless of count.")

        return impact
