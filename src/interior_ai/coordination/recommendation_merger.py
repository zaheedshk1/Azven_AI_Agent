from typing import List, Dict, Any
from src.interior_ai.coordination.coordination_models import AgentRecommendation, AgentPriority

class RecommendationMerger:
    """
    Centralized recommendation aggregation and ranking.
    """
    def merge_recommendations(self, agent_recommendations: List[AgentRecommendation]) -> List[AgentRecommendation]:
        """
        Merges, deduplicates, and ranks recommendations by impact and priority.
        """
        if not agent_recommendations:
            return []

        # Deduplication logic (simplified based on suggestion text)
        seen_suggestions = set()
        unique_recommendations = []
        for rec in agent_recommendations:
            if rec.suggestion not in seen_suggestions:
                unique_recommendations.append(rec)
                seen_suggestions.add(rec.suggestion)

        # Ranking logic
        priority_map = {
            AgentPriority.CRITICAL: 0,
            AgentPriority.HIGH: 1,
            AgentPriority.MEDIUM: 2,
            AgentPriority.LOW: 3
        }
        
        ranked_recommendations = sorted(
            unique_recommendations,
            key=lambda x: (priority_map[x.priority], -sum(x.impact.values()))
        )

        return ranked_recommendations

    def group_by_zone(self, recommendations: List[AgentRecommendation]) -> Dict[str, List[AgentRecommendation]]:
        """
        Groups recommendations by zone/category.
        """
        grouped = {}
        for rec in recommendations:
            if rec.category not in grouped:
                grouped[rec.category] = []
            grouped[rec.category].append(rec)
        return grouped
