from typing import List, Dict, Any
from ..models.financial_models import CostConflict, BudgetTier, BudgetExpectation

class FinancialConflictEngine:
    def __init__(self):
        pass

    def detect_conflicts(self, tier: BudgetTier, expectations: BudgetExpectation, selections: List[str]) -> List[CostConflict]:
        conflicts = []
        
        # 1. Budget Overrun Conflict
        if expectations.mismatch_detected:
            conflicts.append(CostConflict(
                severity="HIGH",
                category="Budget Overrun",
                description="Client budget is significantly lower than estimated cost for the selected tier.",
                impact_amount=expectations.estimated_cost_range[0] - expectations.client_budget,
                recovery_plan=["Reduce scope", "Switch to lower budget tier", "Phased execution"]
            ))
            
        # 2. Material Mismatch Conflict
        luxury_items = ["Italian Marble", "Solid Teak", "Imported Lighting"]
        if tier == BudgetTier.ECONOMY:
            detected_luxury = [s for s in selections if any(l in s for l in luxury_items)]
            if detected_luxury:
                conflicts.append(CostConflict(
                    severity="MEDIUM",
                    category="Material Mismatch",
                    description=f"Luxury materials {detected_luxury} selected for Economy budget.",
                    impact_amount=len(detected_luxury) * 50000.0,
                    recovery_plan=["Suggest premium local alternatives", "Limit luxury to one focal wall"]
                ))
                
        # 3. Hidden Cost Detection
        if "Civil Work" not in selections and tier != BudgetTier.PREMIUM:
            conflicts.append(CostConflict(
                severity="LOW",
                category="Hidden Cost",
                description="Civil work not explicitly accounted for, often leading to 15-20% hidden costs.",
                impact_amount=expectations.client_budget * 0.15,
                recovery_plan=["Allocate buffer for civil adjustments", "Review site condition"]
            ))
            
        return conflicts
