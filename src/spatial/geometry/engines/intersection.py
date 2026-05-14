from typing import List, Tuple, Optional
from shapely.geometry import LineString, Point
from ..core.precision import PrecisionToleranceSystem

class WallIntersectionEngine:
    """
    Deterministic geometry engine for calculating wall intersections and junctions.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def find_intersection(self, wall1: Tuple[Tuple[float, float], Tuple[float, float]], 
                          wall2: Tuple[Tuple[float, float], Tuple[float, float]]) -> Optional[Tuple[float, float]]:
        """Finds the intersection point of two wall segments."""
        l1 = LineString(wall1)
        l2 = LineString(wall2)
        
        if l1.intersects(l2):
            intersection = l1.intersection(l2)
            if isinstance(intersection, Point):
                return self.precision.round_point((intersection.x, intersection.y))
            elif not intersection.is_empty:
                # Could be a line segment if walls are collinear and overlapping
                # Return the start of the intersection in that case
                coords = list(intersection.coords)
                if coords:
                    return self.precision.round_point(coords[0])
        return None

    def calculate_junctions(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[float, float]]:
        """Identifies all junction points (where 2 or more walls meet)."""
        points = []
        for i in range(len(walls)):
            for j in range(i + 1, len(walls)):
                inter = self.find_intersection(walls[i], walls[j])
                if inter:
                    points.append(inter)
        
        # Remove duplicates
        unique_junctions = []
        for p in points:
            if not any(self.precision.are_points_equal(p, up) for up in unique_junctions):
                unique_junctions.append(p)
                
        return unique_junctions

    def split_walls_at_junctions(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
        """Splits wall segments so that they only meet at endpoints."""
        all_junctions = self.calculate_junctions(walls)
        split_walls = []
        
        for wall in walls:
            p1, p2 = wall
            wall_line = LineString([p1, p2])
            
            # Find all junctions that lie on this wall (not including endpoints)
            junctions_on_wall = []
            for j in all_junctions:
                j_point = Point(j)
                if wall_line.distance(j_point) < self.precision.tolerance:
                    if not self.precision.are_points_equal(j, p1) and not self.precision.are_points_equal(j, p2):
                        junctions_on_wall.append(j)
            
            if not junctions_on_wall:
                split_walls.append(wall)
            else:
                # Sort junctions by distance from p1
                junctions_on_wall.sort(key=lambda x: Point(p1).distance(Point(x)))
                
                curr_p = p1
                for j in junctions_on_wall:
                    split_walls.append((curr_p, j))
                    curr_p = j
                split_walls.append((curr_p, p2))
                
        return split_walls
