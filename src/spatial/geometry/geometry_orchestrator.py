from typing import List, Dict, Any, Tuple
from shapely.geometry import Polygon, LineString

from .engines.polygon import PolygonGenerationEngine
from .engines.intersection import WallIntersectionEngine
from .engines.reconstruction import RoomBoundaryReconstructionEngine
from .engines.opening import OpeningDetectionEngine
from .engines.topology import SpatialTopologyGraph
from .engines.clash import GeometricClashDetection
from .core.normalization import GeometryNormalizationEngine
from .core.cleanup import GeometryCleanupEngine
from .validation.integrity import GeometryIntegrityValidator
from .validation.traceability import GeometryTraceabilitySystem

from ..models.spatial_models import GeometryResult, RoomGeometry, GeometryWarning, SpatialRelationship

class GeometryOrchestrator:
    """
    Synthesizes geometry and spatial intelligence using deterministic math.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.tolerance = tolerance_mm
        self.normalization = GeometryNormalizationEngine(tolerance_mm)
        self.cleanup = GeometryCleanupEngine(tolerance_mm)
        self.intersection = WallIntersectionEngine(tolerance_mm)
        self.polygon_gen = PolygonGenerationEngine(tolerance_mm)
        self.reconstruction = RoomBoundaryReconstructionEngine(tolerance_mm)
        self.opening_detector = OpeningDetectionEngine(tolerance_mm)
        self.topology_graph = SpatialTopologyGraph(tolerance_mm)
        self.clash_detector = GeometricClashDetection(tolerance_mm)
        self.validator = GeometryIntegrityValidator(tolerance_mm)
        self.traceability = GeometryTraceabilitySystem()

    def analyze_spatial_structure(self, data: Dict[str, Any]) -> GeometryResult:
        """
        Main entry point for Phase 22 Geometry Intelligence.
        Replaces symbolic property checks with deterministic Shapely math.
        """
        raw_walls = data.get("walls", [])
        raw_openings = data.get("openings", [])
        
        # 1. Normalize and Cleanup
        cleaned_walls = self.cleanup.remove_duplicate_segments(raw_walls)
        self.traceability.log_operation("CLEANUP_DUPLICATES", raw_walls, cleaned_walls)
        
        merged_walls = self.cleanup.merge_collinear_segments(cleaned_walls)
        self.traceability.log_operation("MERGE_COLLINEAR", cleaned_walls, merged_walls)
        
        # 2. Reconstruct Rooms from Walls
        room_polygons = self.reconstruction.reconstruct_rooms(merged_walls)
        self.traceability.log_operation("ROOM_RECONSTRUCTION", merged_walls, room_polygons)
        
        # 3. Analyze Rooms
        room_data_results = []
        warnings = []
        room_map = {}
        
        for i, poly in enumerate(room_polygons):
            room_id = f"ROOM_{i+1}"
            props = self.polygon_gen.calculate_polygon_properties(poly)
            
            room_map[room_id] = poly
            
            room_data_results.append(RoomGeometry(
                room_id=room_id,
                points=list(poly.exterior.coords),
                is_closed=True,
                area_sqm=props["area_sqm"],
                perimeter_m=props["perimeter_m"],
                aspect_ratio=(props["bounds"][2] - props["bounds"][0]) / max(1, (props["bounds"][3] - props["bounds"][1])),
                is_convex=props["is_convex"]
            ))
            
            # Validation Warnings
            if props["area_sqm"] < 4.0:
                warnings.append(GeometryWarning(
                    warning_type="TINY_SPACE",
                    message=f"Room {room_id} is very small ({props['area_sqm']:.2f} sqm).",
                    impact="Functional utility limited.",
                    severity="MEDIUM"
                ))

        # 4. Topology & Adjacency
        self.topology_graph.build_graph(room_map, raw_openings)
        
        topology_results = []
        for u, v, d in self.topology_graph.graph.edges(data=True):
            topology_results.append(SpatialRelationship(
                room_a=u,
                room_b=v,
                relationship="ADJACENT",
                shared_length_mm=d.get("length", 0)
            ))

        # 5. Clash Detection
        elements = [{"id": rid, "geometry": p} for rid, p in room_map.items()]
        clashes = self.clash_detector.detect_clashes(elements)
        self.traceability.log_operation("CLASH_DETECTION", elements, clashes)
        
        for clash in clashes:
            warnings.append(GeometryWarning(
                warning_type="GEOMETRIC_CLASH",
                message=f"Clash between {clash['element_a']} and {clash['element_b']}.",
                impact="Overlapping spatial zones.",
                severity=clash["severity"]
            ))

        # 6. Leak Detection
        leaks = self.reconstruction.detect_room_leaks(merged_walls)
        self.traceability.log_operation("LEAK_DETECTION", merged_walls, leaks)
        
        for leak in leaks:
            warnings.append(GeometryWarning(
                warning_type="GEOMETRIC_LEAK",
                message=f"Potential geometry leak at {leak}.",
                impact="Unclosed spatial loops.",
                severity="HIGH"
            ))

        status = "PASS" if not any(w.severity == "HIGH" for w in warnings) else "FAIL"
        
        return GeometryResult(
            status=status,
            score=0.85 if status == "PASS" else 0.3,
            room_data=room_data_results,
            topology=topology_results,
            warnings=warnings,
            metadata={
                "total_rooms": len(room_polygons),
                "total_walls": len(merged_walls),
                "leaks_detected": len(leaks),
                "trace_history_count": len(self.traceability.get_history())
            }
        )
