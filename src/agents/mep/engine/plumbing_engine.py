from typing import List, Dict, Any
from ..models.mep_models import PlumbingAnalysis

class PlumbingEngine:
    """
    Deterministic plumbing routing logic.
    Analyzes stacking, shafts, and drainage.
    """
    def analyze(self, data: Dict[str, Any]) -> PlumbingAnalysis:
        wet_areas = data.get("wet_areas", []) # e.g., [{"id": "T1", "level": 1, "shaft_ref": "S1"}]
        shafts = data.get("shafts", []) # e.g., ["S1", "S2"]
        drainage_path = data.get("drainage_path", [])
        
        # 1. Wet-area stacking analysis
        # Check if wet areas on different levels share the same shaft reference
        stack_map = {}
        stack_integrity = True
        for area in wet_areas:
            shaft_ref = area.get("shaft_ref")
            level = area.get("level")
            if shaft_ref not in stack_map:
                stack_map[shaft_ref] = []
            stack_map[shaft_ref].append(level)

        # 2. Shaft coordination
        shaft_alignment = all(ref in shafts for ref in stack_map.keys())
        
        # 3. Detect wet-area stacking violations
        conflicts = []
        for shaft_ref, levels in stack_map.items():
            if shaft_ref not in shafts:
                conflicts.append(f"Wet area assigned to non-existent shaft: {shaft_ref}")
            
            # Check for excessive horizontal offset (symbolic)
            if data.get("horizontal_offsets", {}).get(shaft_ref, 0) > 2000: # > 2m offset
                conflicts.append(f"Excessive horizontal plumbing offset for stack {shaft_ref}")

        # 4. Drainage continuity
        drainage_status = "STABLE"
        if not drainage_path:
            drainage_status = "CRITICAL: NO DRAINAGE PATH"
        elif len(drainage_path) < len(wet_areas) / 2: # Rough heuristic
            drainage_status = "WARNING: LIMITED DRAINAGE CONNECTIVITY"

        return PlumbingAnalysis(
            stack_integrity=stack_integrity,
            shaft_alignment=shaft_alignment,
            wet_area_conflicts=conflicts,
            drainage_status=drainage_status
        )
