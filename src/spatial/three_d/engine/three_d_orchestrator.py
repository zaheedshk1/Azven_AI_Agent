from typing import List, Dict, Any
from .volume_engine import VolumeEngine
from .elevation_engine import ElevationEngine
from .height_analysis_engine import HeightAnalysisEngine
from .ceiling_clearance_engine import CeilingClearanceEngine
from .staircase_3d_engine import Staircase3DEngine
from .vertical_connectivity_engine import VerticalConnectivityEngine
from .floor_stack_engine import FloorStackEngine
from .spatial_projection_engine import SpatialProjectionEngine
from ..models.three_d_models import Spatial3DResult

class ThreeDOrchestrator:
    """
    Orchestrates full 2D to 3D symbolic spatial analysis.
    """
    def __init__(self):
        self.volume = VolumeEngine()
        self.elevation = ElevationEngine()
        self.height_analysis = HeightAnalysisEngine()
        self.clearance = CeilingClearanceEngine()
        self.staircase = Staircase3DEngine()
        self.connectivity = VerticalConnectivityEngine()
        self.stack = FloorStackEngine()
        self.projection = SpatialProjectionEngine()

    def analyze_3d(self, data: Dict[str, Any]) -> Spatial3DResult:
        elements = data.get("elements", [])
        connections = data.get("connections", [])
        floors = data.get("floors", [])
        
        volume_analysis = self.volume.analyze_volume(elements)
        height_profiles = self.elevation.generate_profiles(elements)
        clearance_reports = self.clearance.check_clearance(elements)
        staircase_continuity = self.staircase.validate_continuity(elements) # Elements might contain stairs
        vertical_connections = self.connectivity.analyze_connectivity(connections)
        floor_stacks = self.stack.analyze_stacks(floors)
        
        # Add height validation results to clearance reports for unified output
        height_violations = self.height_analysis.validate_heights(height_profiles)
        for hv in height_violations:
            clearance_reports.append({
                "element_id": hv["element_id"],
                "type": "CEILING",
                "required_m": hv["required"],
                "actual_m": hv["actual"],
                "status": "FAIL",
                "safety_risk": "MEDIUM"
            })

        return Spatial3DResult(
            status="SUCCESS",
            volume_analysis=volume_analysis,
            height_profiles=height_profiles,
            vertical_connections=vertical_connections,
            staircase_continuity=staircase_continuity,
            clearance_reports=clearance_reports,
            floor_stacks=floor_stacks,
            metadata={"processed_elements": len(elements)}
        )
