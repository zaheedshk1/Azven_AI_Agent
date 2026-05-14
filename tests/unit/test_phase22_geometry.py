import pytest
from shapely.geometry import Polygon
from src.spatial.geometry.geometry_orchestrator import GeometryOrchestrator

@pytest.fixture
def orchestrator():
    return GeometryOrchestrator()

def test_wall_intersection(orchestrator):
    wall1 = ((0, 0), (10, 0))
    wall2 = ((5, -5), (5, 5))
    inter = orchestrator.intersection.find_intersection(wall1, wall2)
    assert inter == (5, 0)

def test_room_reconstruction(orchestrator):
    # Square room made of 4 walls
    walls = [
        ((0, 0), (5000, 0)),
        ((5000, 0), (5000, 5000)),
        ((5000, 5000), (0, 5000)),
        ((0, 5000), (0, 0))
    ]
    rooms = orchestrator.reconstruction.reconstruct_rooms(walls)
    assert len(rooms) == 1
    assert rooms[0].area == 25000000.0 # 5000 * 5000

def test_t_junction_splitting(orchestrator):
    # T-junction: wall1 is long, wall2 meets it in the middle
    wall1 = ((0, 0), (10000, 0))
    wall2 = ((5000, 0), (5000, 5000))
    
    split_walls = orchestrator.intersection.split_walls_at_junctions([wall1, wall2])
    # wall1 should be split into two: (0,0)-(5000,0) and (5000,0)-(10000,0)
    assert len(split_walls) == 3
    
def test_overlapping_walls_cleanup(orchestrator):
    # Two identical walls
    wall1 = ((0, 0), (5000, 0))
    wall2 = ((0, 0), (5000, 0))
    
    cleaned = orchestrator.cleanup.remove_duplicate_segments([wall1, wall2])
    assert len(cleaned) == 1

def test_room_adjacency(orchestrator):
    # Two adjacent square rooms
    walls = [
        ((0, 0), (5000, 0)),
        ((5000, 0), (5000, 5000)),
        ((5000, 5000), (0, 5000)),
        ((0, 5000), (0, 0)),
        ((5000, 0), (10000, 0)),
        ((10000, 0), (10000, 5000)),
        ((10000, 5000), (5000, 5000))
    ]
    
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    
    assert len(result.room_data) == 2
    assert len(result.topology) == 1
    assert result.topology[0].relationship == "ADJACENT"
    assert result.topology[0].shared_length_mm == 5000.0

def test_clash_detection(orchestrator):
    # Two overlapping rooms
    # Room 1: (0,0) to (5000,5000)
    # Room 2: (2000,2000) to (7000,7000)
    
    poly1 = Polygon([(0, 0), (5000, 0), (5000, 5000), (0, 5000)])
    poly2 = Polygon([(2000, 2000), (7000, 2000), (7000, 7000), (2000, 7000)])
    
    elements = [
        {"id": "ROOM_1", "geometry": poly1},
        {"id": "ROOM_2", "geometry": poly2}
    ]
    
    clashes = orchestrator.clash_detector.detect_clashes(elements)
    assert len(clashes) == 1
    assert clashes[0]["clash_type"] == "HARD"

def test_leak_detection(orchestrator):
    # U-shape (not closed)
    walls = [
        ((0, 0), (5000, 0)),
        ((5000, 0), (5000, 5000)),
        ((5000, 5000), (0, 5000))
    ]
    
    leaks = orchestrator.reconstruction.detect_room_leaks(walls)
    assert len(leaks) == 2 # (0,0) and (0,5000) are endpoints not shared
