from typing import List, Dict, Any, Optional

class ConfidenceEngine:
    """
    Calculates confidence for architectural recommendations.
    """
    @staticmethod
    def calculate_confidence(item_type: str, rules_count: int, historical_success: float) -> float:
        base = 0.5
        
        if item_type == "FIX":
            base += 0.3 # Deterministic fixes are higher confidence
            
        base += min(0.1, rules_count * 0.05)
        base += min(0.1, historical_success * 0.1)
        
        return round(min(1.0, base), 2)
