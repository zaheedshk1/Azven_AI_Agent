from typing import List, Dict, Any
from .pathfinding_engine import PathfindingEngine
from .accessibility_engine import AccessibilityEngine
from .evacuation_engine import EvacuationEngine
from .bottleneck_engine import BottleneckEngine
from .flow_analysis_engine import FlowAnalysisEngine
from ..models.circulation_models import CirculationResult, PathAnalysis

class CirculationOrchestrator:
    """
    Synthesizes circulation and movement intelligence.
    """
    def __init__(self):
        self.pathfinding = PathfindingEngine()
        self.accessibility = AccessibilityEngine()
        self.evacuation = EvacuationEngine()
        self.bottleneck = BottleneckEngine()
        self.flow = FlowAnalysisEngine()

    def analyze_circulation(self, data: Dict[str, Any]) -> CirculationResult:
        graph = data.get("graph", {})
        node_data = data.get("node_data", {})
        exit_nodes = data.get("exit_nodes", [])
        
        # 1. Pathfinding & Continuity
        paths = []
        travel_distances = {}
        dead_ends = self.pathfinding.detect_dead_ends(graph, exit_nodes)
        
        for start_node in graph:
            if start_node in exit_nodes: continue
            best_path = {"distance": float('inf'), "nodes": [], "found": False}
            for exit_node in exit_nodes:
                p = self.pathfinding.find_path(start_node, exit_node, graph)
                if p["found"] and p["distance"] < best_path["distance"]:
                    best_path = p
            
            if best_path["found"]:
                travel_distances[start_node] = best_path["distance"]
                paths.append(PathAnalysis(
                    nodes=best_path["nodes"],
                    total_distance_mm=best_path["distance"],
                    continuity=True,
                    is_redundant=False,
                    dead_end_detected=start_node in dead_ends
                ))

        # 2. Accessibility
        # Check longest primary path for accessibility
        longest_path = max(paths, key=lambda p: p.total_distance_mm, default=None)
        acc_res = self.accessibility.analyze_accessibility(
            longest_path.nodes if longest_path else [], 
            node_data
        )

        # 3. Evacuation
        evac_res = self.evacuation.analyze_evacuation(graph, exit_nodes, travel_distances)

        # 4. Bottlenecks
        bottlenecks = self.bottleneck.detect_bottlenecks(node_data)

        # 5. Efficiency
        efficiency = self.flow.analyze_efficiency(
            data.get("total_area", 100.0), 
            data.get("circulation_area", 20.0)
        )

        status = "PASS" if evac_res.evacuation_score > 0.6 and acc_res.is_accessible else "FAIL"
        
        return CirculationResult(
            status=status,
            overall_score=(evac_res.evacuation_score + acc_res.accessibility_score + efficiency.efficiency_score) / 3.0,
            paths=paths,
            accessibility=acc_res,
            evacuation=evac_res,
            bottlenecks=bottlenecks,
            efficiency=efficiency,
            metadata={"total_paths": len(paths), "dead_ends": dead_ends}
        )
