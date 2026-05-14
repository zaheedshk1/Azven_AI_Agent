from typing import List, Dict, Any
from ..models.three_d_models import RoomVolumeMetrics, VolumeAnalysis

class VolumeEngine:
    """
    Calculates room volume and volumetric efficiency.
    """
    def analyze_volume(self, elements: List[Dict[str, Any]]) -> VolumeAnalysis:
        metrics = []
        total_vol = 0.0
        
        for e in elements:
            area = e.get("area_sqm", 0)
            height = e.get("height_m", 3.0)
            volume = area * height
            
            usable_ratio = e.get("usable_volume_ratio", 0.9)
            usable_vol = volume * usable_ratio
            
            metrics.append(RoomVolumeMetrics(
                room_id=e.get("id", "UNK"),
                floor_area_sqm=float(area),
                height_m=float(height),
                total_volume_cum=float(volume),
                usable_volume_cum=float(usable_vol),
                volumetric_efficiency=float(usable_ratio)
            ))
            total_vol += volume

        utilization = 0.85 # Symbolic default
        if len(metrics) > 0:
            utilization = sum(m.volumetric_efficiency for m in metrics) / len(metrics)

        return VolumeAnalysis(
            total_building_volume_cum=total_vol,
            room_metrics=metrics,
            volumetric_utilization_ratio=utilization
        )
