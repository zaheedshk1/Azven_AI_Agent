from typing import List, Dict, Any
from .dead_space_detector import DeadSpaceDetector
from .adjacency_optimizer import AdjacencyOptimizer
from .circulation_optimizer import CirculationOptimizer
from .accessibility_optimizer import AccessibilityOptimizer
from .zoning_optimizer import ZoningOptimizer
from .efficiency_engine import EfficiencyEngine
from .layout_optimizer import LayoutOptimizer
from ..models.optimization_models import OptimizationResult

class OptimizationOrchestrator:
    """
    Orchestrates full layout optimization analysis.
    """
    def __init__(self):
        self.dead_space = DeadSpaceDetector()
        self.adjacency = AdjacencyOptimizer()
        self.circulation = CirculationOptimizer()
        self.accessibility = AccessibilityOptimizer()
        self.zoning = ZoningOptimizer()
        self.efficiency = EfficiencyEngine()
        self.layout = LayoutOptimizer()

    def analyze_layout(self, data: Dict[str, Any]) -> OptimizationResult:
        elements = data.get("elements", [])
        relationships = data.get("relationships", [])
        paths = data.get("paths", [])
        
        # 1. Run individual engines
        dead_space_report = self.dead_space.detect(elements)
        adj_score = self.adjacency.evaluate(relationships)
        circ_score = self.circulation.evaluate(paths)
        acc_score = self.accessibility.evaluate(elements)
        zoning_val = self.zoning.evaluate_zoning(elements)
        eff_metrics = self.efficiency.calculate_metrics(elements)
        
        # 2. Generate recommendations
        recommendations = []
        recommendations.extend(self.dead_space.generate_recommendations(dead_space_report))
        recommendations.extend(self.adjacency.generate_recommendations(adj_score))
        recommendations.extend(self.circulation.generate_recommendations(circ_score))
        recommendations.extend(self.accessibility.generate_recommendations(acc_score))
        recommendations.extend(self.zoning.generate_recommendations(zoning_val))
        
        # 3. Synthesize final scores
        final_scores = self.layout.synthesize_score(
            efficiency=eff_metrics.efficiency_ratio * 100,
            adjacency=adj_score.score,
            circulation=circ_score.score,
            accessibility=acc_score.score,
            zoning=zoning_val
        )
        
        return OptimizationResult(
            status="SUCCESS",
            scores=final_scores,
            metrics=eff_metrics,
            recommendations=recommendations,
            dead_space=dead_space_report,
            metadata={"processed_elements": len(elements)}
        )
