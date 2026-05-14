from typing import Dict, Any, List
from ..models.financial_models import FinancialReasoningResponse
from ..engines.segmentation_engine import BudgetSegmentationEngine
from ..engines.luxury_balancer import LuxuryBudgetBalancer
from ..engines.expectation_engine import CostExpectationEngine
from ..engines.upgrade_downgrade_engine import UpgradeDowngradeEngine
from ..engines.phase_planner import ExecutionPhasePlanner
from ..engines.roi_engine import ROIRecommendationEngine
from ..engines.conflict_engine import FinancialConflictEngine
from ..traces.trace_engine import FinancialReasoningTraceEngine

class FinancialService:
    def __init__(self):
        self.segmentation_engine = BudgetSegmentationEngine()
        self.balancer = LuxuryBudgetBalancer()
        self.expectation_engine = CostExpectationEngine()
        self.up_down_engine = UpgradeDowngradeEngine()
        self.phase_planner = ExecutionPhasePlanner()
        self.roi_engine = ROIRecommendationEngine()
        self.conflict_engine = FinancialConflictEngine()
        self.trace_engine = FinancialReasoningTraceEngine()

    def analyze_client_finances(self, client_data: Dict[str, Any]) -> FinancialReasoningResponse:
        # 1. Profile
        profile = self.segmentation_engine.classify_client(client_data)
        
        # 2. Expectations
        expectations = self.expectation_engine.evaluate_expectations(client_data, profile.tier)
        
        # 3. Selections/Desires
        selections = client_data.get("preferences", {}).get("materials", []) + client_data.get("preferences", {}).get("items", [])
        
        # 4. Balancing
        balance_results = self.balancer.balance(profile, selections)
        
        # 5. Upgrades/Downgrades
        up_down_results = self.up_down_engine.suggest_changes(profile.tier, selections)
        
        # 6. ROI
        roi_analysis = self.roi_engine.analyze_roi(profile.tier, selections)
        
        # 7. Phasing
        phasing = self.phase_planner.create_plan(profile.tier, client_data.get("total_budget", 0))
        
        # 8. Conflicts
        conflicts = self.conflict_engine.detect_conflicts(profile.tier, expectations, selections)
        
        # 9. Trace
        logic = profile.tier_logic + expectations.warnings + [phasing.phasing_strategy]
        trace = self.trace_engine.generate_trace(
            logic_steps=logic,
            impact={"realism_score": expectations.realism_score, "tier": profile.tier.value},
            confidence=0.92
        )
        
        return FinancialReasoningResponse(
            profile=profile,
            expectations=expectations,
            conflicts=conflicts,
            roi_analysis=roi_analysis,
            upgrades=up_down_results["upgrades"],
            downgrades=up_down_results["downgrades"],
            phasing=phasing,
            trace=trace
        )
