from typing import List, Dict, Any
from src.reasoning.context.models.tradeoff_model import TradeoffModel, TradeoffItem

class TradeoffEngine:
    """
    Analyzes competing architectural priorities and provides tradeoff evaluations.
    """
    @staticmethod
    def evaluate_tradeoffs(proposed_changes: Dict[str, Any]) -> TradeoffModel:
        items = []
        total_score = 0.0

        if "corridor_width" in proposed_changes:
            val = proposed_changes["corridor_width"]
            if val > 1200:
                item = TradeoffItem(
                    benefit="Improved evacuation speed and safety.",
                    penalty="Reduction in usable carpet area for rooms.",
                    score=0.4,
                    category="Circulation vs Space"
                )
                items.append(item)
                total_score += 0.4
            else:
                item = TradeoffItem(
                    benefit="Maximizes usable floor area.",
                    penalty="Increased congestion risk during emergencies.",
                    score=-0.2,
                    category="Space vs Safety"
                )
                items.append(item)
                total_score -= 0.2

        if "fire_doors" in proposed_changes:
            item = TradeoffItem(
                benefit="Enhanced fire containment.",
                penalty="Increased initial construction cost.",
                score=0.6,
                category="Safety vs Cost"
            )
            items.append(item)
            total_score += 0.6

        recommendation = "Positive net benefit. Proceed with safety prioritizations." if total_score > 0 else "High spatial penalty. Consider alternative egress strategies."

        return TradeoffModel(
            tradeoffs=items,
            overall_recommendation=recommendation,
            net_score=round(total_score, 2)
        )
