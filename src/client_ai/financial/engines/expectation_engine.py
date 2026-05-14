from typing import List, Dict, Any
from ..models.financial_models import BudgetExpectation, BudgetTier
from ..heuristics.budget_heuristics import UNIT_COSTS

class CostExpectationEngine:
    def __init__(self):
        pass

    def evaluate_expectations(self, client_data: Dict[str, Any], tier: BudgetTier) -> BudgetExpectation:
        """
        Evaluates if client expectations align with their budget.
        """
        client_budget = client_data.get("total_budget", 0)
        project_area = client_data.get("project_area", 1000)
        
        expected_unit_cost = UNIT_COSTS.get(tier.value, 2500)
        estimated_min = project_area * expected_unit_cost * 0.9
        estimated_max = project_area * expected_unit_cost * 1.2
        
        mismatch = False
        warnings = []
        
        if client_budget < estimated_min:
            mismatch = True
            warnings.append(f"Budget of {client_budget} is below the estimated minimum of {estimated_min:.0f} for a {tier.value} project.")
            
        realism_score = 1.0 - (abs(client_budget - (estimated_min + estimated_max)/2) / ((estimated_min + estimated_max)/2))
        realism_score = max(0.1, min(1.0, realism_score))
        
        # Check for unrealistic room count vs area
        room_count = client_data.get("room_count", 0)
        if room_count > 0 and project_area / room_count < 150:
            warnings.append(f"High room count ({room_count}) for small area ({project_area} sqft) may lead to increased execution costs.")
            
        return BudgetExpectation(
            client_budget=client_budget,
            estimated_cost_range=(estimated_min, estimated_max),
            realism_score=realism_score,
            mismatch_detected=mismatch,
            warnings=warnings
        )
