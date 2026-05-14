import pytest
from src.spatial.geometry.geometry_orchestrator import GeometryOrchestrator

@pytest.fixture
def orchestrator():
    return GeometryOrchestrator()

def test_complex_l_shaped_room(orchestrator):
    # L-shaped room
    walls = [
        ((0, 0), (10000, 0)),
        ((10000, 0), (10000, 5000)),
        ((10000, 5000), (5000, 5000)),
        ((5000, 5000), (5000, 10000)),
        ((5000, 10000), (0, 10000)),
        ((0, 10000), (0, 0))
    ]
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    assert len(result.room_data) == 1
    assert result.room_data[0].area_sqm == 75.0 # (10x5) + (5x5) = 50 + 25 = 75
    assert not result.room_data[0].is_convex

def test_room_within_room(orchestrator):
    # Outer room (10x10)
    # Inner room (5x5)
    walls = [
        ((0, 0), (10000, 0)),
        ((10000, 0), (10000, 10000)),
        ((10000, 10000), (0, 10000)),
        ((0, 10000), (0, 0)),
        # Inner room
        ((2000, 2000), (7000, 2000)),
        ((7000, 2000), (7000, 7000)),
        ((7000, 7000), (2000, 7000)),
        ((2000, 7000), (2000, 2000))
    ]
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    # Polygonize should find two polygons (one for inner, one for outer ring)
    # Shapely polygonize creates separate polygons for each hole if they are enclosed by walls
    assert len(result.room_data) == 2

def test_broken_loop_with_leak(orchestrator):
    # Square room with a 10mm gap
    walls = [
        ((0, 0), (5000, 0)),
        ((5000, 0), (5000, 5000)),
        ((5000, 5000), (10, 5000)), # Gap here
        ((0, 5000), (0, 0))
    ]
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    assert len(result.room_data) == 0
    assert any(w.warning_type == "GEOMETRIC_LEAK" for w in result.warnings)

def test_collinear_merge_and_polygonize(orchestrator):
    # One side of square is two segments
    walls = [
        ((0, 0), (2500, 0)), # Segment 1
        ((2500, 0), (5000, 0)), # Segment 2
        ((5000, 0), (5000, 5000)),
        ((5000, 5000), (0, 5000)),
        ((0, 5000), (0, 0))
    ]
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    assert len(result.room_data) == 1
    assert result.room_data[0].area_sqm == 25.0
