from typing import List, Dict, Any
from ..models.optimization_models import LayoutScore

class LayoutOptimizer:
    """
    Synthesizes multi-factor optimization scores.
    """
    def synthesize_score(self, 
                         efficiency: float, 
                         adjacency: float, 
                         circulation: float, 
                         accessibility: float, 
                         zoning: float) -> LayoutScore:
        
        # Weighted average for overall score
        overall = (efficiency * 0.2 + 
                   adjacency * 0.2 + 
                   circulation * 0.3 + 
                   accessibility * 0.2 + 
                   zoning * 0.1)
        
        return LayoutScore(
            overall_score=overall,
            efficiency_score=efficiency,
            adjacency_score=adjacency,
            circulation_score=circulation,
            accessibility_score=accessibility,
            zoning_score=zoning
        )
