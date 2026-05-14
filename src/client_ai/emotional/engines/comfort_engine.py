from typing import List, Dict, Any
from ..models.emotional_models import ComfortSignal

class ComfortIntelligenceEngine:
    def __init__(self):
        pass

    def evaluate_comfort(self, spatial_data: Dict[str, Any]) -> List[ComfortSignal]:
        """
        Evaluates spatial comfort based on geometry, furniture density, and circulation.
        """
        signals = []
        
        # 1. Visual Comfort (Spaciousness)
        room_area = spatial_data.get("area", 0)
        furniture_count = spatial_data.get("furniture_count", 0)
        density = furniture_count / (room_area / 10) if room_area > 0 else 0 # objects per 10 sqm
        
        visual_score = 1.0 - (density * 0.1)
        visual_score = max(0.2, min(1.0, visual_score))
        
        signals.append(ComfortSignal(
            category="Visual",
            score=visual_score,
            triggers=["High furniture density"] if density > 5 else ["Spacious layout"],
            optimizations=["Increase negative space", "Reduce decorative clutter"] if density > 5 else []
        ))
        
        # 2. Circulation Comfort
        bottlenecks = spatial_data.get("bottlenecks", [])
        circ_score = 1.0 - (len(bottlenecks) * 0.2)
        circ_score = max(0.1, min(1.0, circ_score))
        
        signals.append(ComfortSignal(
            category="Ergonomic",
            score=circ_score,
            triggers=[f"Detected {len(bottlenecks)} circulation bottlenecks"] if bottlenecks else ["Clear movement paths"],
            optimizations=["Widen primary corridors", "Relocate blocking furniture"] if bottlenecks else []
        ))
        
        # 3. Acoustic Comfort
        is_near_noisy_zone = spatial_data.get("near_noisy_zone", False)
        acoustic_score = 0.4 if is_near_noisy_zone else 0.8
        
        signals.append(ComfortSignal(
            category="Acoustic",
            score=acoustic_score,
            triggers=["Proximity to high-activity zone"] if is_near_noisy_zone else ["Quiet location"],
            optimizations=["Add acoustic paneling", "Use heavy soft furnishings"] if is_near_noisy_zone else []
        ))
        
        return signals
