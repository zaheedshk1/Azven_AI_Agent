from typing import List, Dict, Any, Tuple
from shapely.geometry import Polygon, LineString, Point
from ..core.precision import PrecisionToleranceSystem

class GeometricClashDetection:
    """
    Deterministic clash detection for architectural elements.
    Detects hard clashes (intersections) and soft clashes (proximity violations).
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def detect_clashes(self, elements: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detects geometric intersections between architectural elements."""
        clashes = []
        for i in range(len(elements)):
            for j in range(i + 1, len(elements)):
                e1, e2 = elements[i], elements[j]
                g1, g2 = e1.get("geometry"), e2.get("geometry")
                
                if not g1 or not g2: continue
                
                if g1.intersects(g2):
                    intersection = g1.intersection(g2)
                    # Significant intersection check
                    if intersection.area > self.precision.tolerance**2 or intersection.length > self.precision.tolerance:
                        clashes.append({
                            "element_a": e1.get("id"),
                            "element_b": e2.get("id"),
                            "clash_type": "HARD",
                            "severity": "HIGH" if intersection.area > 10000 else "MEDIUM",
                            "intersection_area": intersection.area
                        })
                elif g1.distance(g2) < self.precision.tolerance:
                    # Near-miss or touch
                    clashes.append({
                        "element_a": e1.get("id"),
                        "element_b": e2.get("id"),
                        "clash_type": "TOUCH",
                        "severity": "LOW",
                        "distance": g1.distance(g2)
                    })
        return clashes

    def check_clearance(self, element: Dict[str, Any], obstacles: List[Dict[str, Any]], required_clearance_mm: float) -> List[Dict[str, Any]]:
        """Checks for soft clashes (clearance violations)."""
        violations = []
        geom = element.get("geometry")
        if not geom: return []
        
        for obstacle in obstacles:
            obs_geom = obstacle.get("geometry")
            if not obs_geom: continue
            
            dist = geom.distance(obs_geom)
            if dist < required_clearance_mm:
                violations.append({
                    "element": element.get("id"),
                    "obstacle": obstacle.get("id"),
                    "clash_type": "SOFT",
                    "severity": "MEDIUM",
                    "distance": dist,
                    "required": required_clearance_mm
                })
        return violations
