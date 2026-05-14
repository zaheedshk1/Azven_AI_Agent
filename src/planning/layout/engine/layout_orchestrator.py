from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
from src.planning.layout.engine.efficiency_engine import EfficiencyEngine
from src.planning.layout.engine.flow_engine import FlowEngine
from src.planning.layout.engine.daylight_engine import DaylightEngine
from src.planning.layout.engine.ventilation_engine import VentilationEngine
from src.planning.layout.engine.scoring_engine import ScoringEngine
from src.planning.layout.engine.optimization_engine import OptimizationEngine

class LayoutOrchestrator:
    """
    Coordinates all layout intelligence engines to perform comprehensive planning analysis.
    """
    
    def __init__(self):
        self.efficiency_engine = EfficiencyEngine()
        self.flow_engine = FlowEngine()
        self.daylight_engine = DaylightEngine()
        self.ventilation_engine = VentilationEngine()
        self.scoring_engine = ScoringEngine()
        self.optimization_engine = OptimizationEngine()

    def analyze_layout(self, data: Dict[str, Any]) -> Dict[str, Any]:
        # 1. Parse Input
        project_id = data.get("project_id", "UNKNOWN")
        rooms = [RoomLayout(**r) for r in data.get("rooms", [])]
        layout = LayoutModel(
            project_id=project_id,
            rooms=rooms,
            circulation_area=data.get("circulation_area", 0.0),
            total_area=data.get("total_area", 0.0)
        )
        
        # 2. Run Analyses
        eff_res = self.efficiency_engine.analyze_efficiency(layout)
        flow_res = self.flow_engine.analyze_flow(layout)
        day_res = self.daylight_engine.analyze_daylight(layout)
        vent_res = self.ventilation_engine.analyze_ventilation(layout)
        
        results_map = {
            "efficiency": eff_res.model_dump(),
            "flow": flow_res.model_dump(),
            "daylight": day_res.model_dump(),
            "ventilation": vent_res.model_dump()
        }
        
        # 3. Generate Optimizations
        optimizations = self.optimization_engine.generate_optimizations(layout, results_map)
        
        # 4. Calculate Scores
        all_recs = eff_res.recommendations + vent_res.recommendations + optimizations
        score_res = self.scoring_engine.calculate_scores({
            "efficiency": eff_res.score,
            "flow": flow_res.overall_flow_score,
            "daylight": day_res.score,
            "ventilation": vent_res.score,
            "all_recs": list(set(all_recs))
        })
        
        return {
            "project_id": project_id,
            "analysis": results_map,
            "score": score_res.model_dump(),
            "optimizations": optimizations
        }
