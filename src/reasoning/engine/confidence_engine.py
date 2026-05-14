from typing import List, Dict, Any, Optional

class ConfidenceEngine:
    """
    Calculates reasoning confidence scores based on depth and data quality.
    """
    def __init__(self):
        pass

    def calculate_confidence(self, 
                             depth: int, 
                             rules_count: int, 
                             traversed_links: int) -> float:
        """
        Calculates a confidence score between 0.0 and 1.0.
        """
        # Base confidence
        score = 0.5
        
        # Depth contribution
        score += min(0.2, depth * 0.04)
        
        # Rules count contribution
        score += min(0.2, rules_count * 0.02)
        
        # Links traversed contribution
        score += min(0.1, traversed_links * 0.01)
        
        return round(min(1.0, score), 2)
