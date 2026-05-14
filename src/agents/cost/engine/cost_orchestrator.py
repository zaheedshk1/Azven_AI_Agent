from typing import List, Dict, Any
from .boq_engine import BOQEngine
from .estimation_engine import EstimationEngine
from .material_engine import MaterialEngine
from .quantity_engine import QuantityEngine
from .optimization_engine import OptimizationEngine
from .budget_analysis_engine import BudgetAnalysisEngine
from ..models.cost_models import CostResult

class CostOrchestrator:
    """
    Synthesizes cost intelligence from specialized engines.
    """
    def __init__(self):
        self.boq_gen = BOQEngine()
        self.estimator = EstimationEngine()
        self.materials_engine = MaterialEngine()
        self.quantities_engine = QuantityEngine()
        self.optimizer = OptimizationEngine()
        self.budget_analyzer = BudgetAnalysisEngine()

    def analyze_cost(self, data: Dict[str, Any]) -> CostResult:
        # 1. Calculate quantities
        quantities = self.quantities_engine.calculate_quantities(data.get("planning_data", {}))
        
        # 2. Analyze materials
        materials = self.materials_engine.analyze_materials(data.get("material_selections", []))
        
        # 3. Generate BOQ
        rates = data.get("rates", {"Flooring": 2500, "Wall_Finish": 800, "Doors": 15000})
        boq = self.boq_gen.generate_boq(quantities, rates)
        
        # 4. Estimate overall cost
        total_area = sum(q.value for q in quantities if q.category == "Flooring")
        summary = self.estimator.estimate(boq, total_area)
        
        # 5. Budget analysis
        budget_limit = data.get("budget_limit", 1000000)
        analysis = self.budget_analyzer.analyze(boq, budget_limit)
        
        # 6. Optimization
        opts = self.optimizer.optimize(materials, boq)
        
        reasoning = []
        if analysis.status == "OVER_BUDGET":
            reasoning.append(f"Project is over budget by {analysis.overrun:,.2f}.")
            
        for mat in materials:
            if mat.classification == "LUXURY":
                reasoning.append(f"High-cost material '{mat.material_id}' detected in {mat.category}.")
        
        if not reasoning:
            reasoning.append("Cost and material selections are within standard parameters.")

        return CostResult(
            status="PASS" if analysis.status == "WITHIN_BUDGET" else "FAIL",
            score=0.9 if analysis.status == "WITHIN_BUDGET" else 0.5,
            boq=boq,
            summary=summary,
            analysis=analysis,
            optimizations=opts,
            reasoning=reasoning,
            metadata={
                "quantities": [q.dict() for q in quantities],
                "materials": [m.dict() for m in materials]
            }
        )
