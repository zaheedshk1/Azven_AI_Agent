from typing import Tuple

class PrecisionToleranceSystem:
    """
    Handles floating point math tolerances for architectural geometry.
    Standardizes on 1.0mm precision (or configurable).
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.tolerance = tolerance_mm

    def round_coordinate(self, coord: float) -> float:
        return round(coord / self.tolerance) * self.tolerance

    def round_point(self, point: Tuple[float, float]) -> Tuple[float, float]:
        return (self.round_coordinate(point[0]), self.round_coordinate(point[1]))

    def are_points_equal(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> bool:
        return abs(p1[0] - p2[0]) < self.tolerance and abs(p1[1] - p2[1]) < self.tolerance

    def is_zero(self, value: float) -> bool:
        return abs(value) < self.tolerance
