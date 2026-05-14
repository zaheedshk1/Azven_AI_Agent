from typing import Dict, Any
from src.spatial.geometry.geometry_orchestrator import GeometryOrchestrator
from ..models.studio_models import SymbolicState

class TopologyRefresher:
    """
    Triggers recomputation of spatial relationships and topology.
    Utilizes the Phase 22 Geometry Engine for deterministic analysis.
    """
    def __init__(self):
        self.geometry_orchestrator = GeometryOrchestrator()

    def refresh_topology(self, session_id: str, geometry: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs the full spatial analysis on the provided geometry.
        Returns the updated topology list.
        """
        # Analyze spatial structure using Phase 22 Geometry Engine
        analysis = self.geometry_orchestrator.analyze_spatial_structure(geometry)
        
        # Extract topology from analysis (list of SpatialRelationship dicts)
        # Note: We use model_dump() for Pydantic v2 compatibility
        topology = [rel.model_dump() for rel in analysis.topology]
        
        return {
            "topology": topology,
            "status": analysis.status,
            "warnings": [w.model_dump() for w in analysis.warnings]
        }
