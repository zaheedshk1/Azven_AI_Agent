import pytest
from src.interior_ai.furniture.clearance_engine import ClearanceEngine
from src.interior_ai.furniture.furniture_dimensions import FurnitureDimension
from shapely.geometry import box

def test_furniture_polygon_generation():
    engine = ClearanceEngine()
    dims = FurnitureDimension(width=2000, depth=1000, height=500)
    poly = engine.calculate_furniture_polygon([1000, 500, 0], dims)
    assert poly.bounds == (0.0, 0.0, 2000.0, 1000.0)

def test_clearance_polygon_generation():
    engine = ClearanceEngine()
    dims = FurnitureDimension(width=2000, depth=1000, height=500, clearance_front=1000, clearance_sides=500)
    poly = engine.calculate_clearance_polygon([1000, 500, 0], dims)
    # width: 2000 + 500*2 = 3000 -> x bounds: 1000-1500 to 1000+1500 -> -500 to 2500
    # depth: 1000 + 1000(f) + 0(b) = 2000 -> y bounds: 500-500 to 500+1500 -> 0 to 2000
    assert poly.bounds == (1000 - 1500, 500 - 500, 1000 + 1500, 500 + 1500)

def test_collision_detection():
    engine = ClearanceEngine()
    poly1 = box(0, 0, 10, 10)
    poly2 = box(5, 5, 15, 15)
    poly3 = box(20, 20, 30, 30)
    
    assert engine.detect_collision(poly1, poly2) is True
    assert engine.detect_collision(poly1, poly3) is False
