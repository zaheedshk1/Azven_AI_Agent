from typing import List, Dict, Any
from ..models.financial_models import BudgetPhasePlan, BudgetPhase, BudgetTier

class ExecutionPhasePlanner:
    def __init__(self):
        pass

    def create_plan(self, tier: BudgetTier, total_budget: float) -> BudgetPhasePlan:
        """
        Creates a phased execution plan based on budget tier and total budget.
        """
        phases = []
        
        # Phase 1: Shell & Core Essentials
        phases.append(BudgetPhase(
            phase_number=1,
            title="Civil & Essentials",
            description="Core structural work, electrical, plumbing, and basic flooring.",
            items=["Civil Work", "Internal Wiring", "Plumbing Stacks", "Basic Flooring"],
            estimated_cost=total_budget * 0.4,
            priority="CRITICAL"
        ))
        
        # Phase 2: Functional Interiors
        phases.append(BudgetPhase(
            phase_number=2,
            title="Modular & Functional",
            description="Kitchen, wardrobes, and essential storage.",
            items=["Modular Kitchen", "Master Wardrobe", "Basic Painting"],
            estimated_cost=total_budget * 0.35,
            priority="CRITICAL"
        ))
        
        # Phase 3: Aesthetic & Luxury
        phases.append(BudgetPhase(
            phase_number=3,
            title="Aesthetics & Comfort",
            description="Wall treatments, premium lighting, and loose furniture.",
            items=["False Ceiling", "Decorative Lights", "Sofa & Dining"],
            estimated_cost=total_budget * 0.25,
            priority="DEFERRABLE" if tier == BudgetTier.ECONOMY else "OPTIONAL"
        ))
        
        strategy = "Prioritize functional utility in early phases"
        if tier in [BudgetTier.LUXURY, BudgetTier.ULTRA_LUXURY]:
            strategy = "Comprehensive execution with simultaneous luxury finishing"
            
        return BudgetPhasePlan(
            phases=phases,
            total_estimated=total_budget,
            phasing_strategy=strategy
        )
