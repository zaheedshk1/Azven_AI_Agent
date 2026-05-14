from typing import List, Dict, Any, Optional

class RankingEngine:
    """
    Ranks recommendations based on multiple impacts.
    """
    @staticmethod
    def rank_recommendations(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # Composite score calculation
        # Higher score = more important
        for item in items:
            score = 0.0
            # Safety boost
            safety_level = item.get("safety_priority_level", 5)
            score += (10 - safety_level) * 10
            
            # Compliance boost
            if item.get("type") == "FIX":
                score += 50
                
            # Confidence boost
            score += item.get("confidence_score", 0) * 20
            
            item["ranking_score"] = score
            
        return sorted(items, key=lambda x: x["ranking_score"], reverse=True)
