from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from .engine.cost_orchestrator import CostOrchestrator

class CostAgent(BaseAgent):
    """
    Agent responsible for Architectural Cost Intelligence.
    """
    def __init__(self):
        self.domain = "cost"
        self.orchestrator = CostOrchestrator()

    def execute(self, payload: Dict[str, Any]) -> Any:
        action = payload.get("action", "analyze")
        data = payload.get("data", {})

        if action == "analyze":
            return self.orchestrator.analyze_cost(data).dict()
        elif action == "boq":
            quantities = self.orchestrator.quantities_engine.calculate_quantities(data.get("planning_data", {}))
            rates = data.get("rates", {"DEFAULT": 1000.0})
            return {"boq": [item.dict() for item in self.orchestrator.boq_gen.generate_boq(quantities, rates)]}
        elif action == "estimate":
            # Simplified estimation call
            quantities = self.orchestrator.quantities_engine.calculate_quantities(data.get("planning_data", {}))
            boq = self.orchestrator.boq_gen.generate_boq(quantities, data.get("rates", {}))
            total_area = sum(q.value for q in quantities if q.category == "Flooring")
            return self.orchestrator.estimator.estimate(boq, total_area).dict()
        elif action == "materials":
            return {"materials": [m.dict() for m in self.orchestrator.materials_engine.analyze_materials(data.get("material_selections", []))]}
        elif action == "optimize":
            materials = self.orchestrator.materials_engine.analyze_materials(data.get("material_selections", []))
            quantities = self.orchestrator.quantities_engine.calculate_quantities(data.get("planning_data", {}))
            boq = self.orchestrator.boq_gen.generate_boq(quantities, data.get("rates", {}))
            return {"optimizations": [o.dict() for o in self.orchestrator.optimizer.optimize(materials, boq)]}
        else:
            return {"error": f"Unknown action: {action}"}
