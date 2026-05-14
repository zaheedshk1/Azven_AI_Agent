import time
import pytest
from src.spatial.geometry.geometry_orchestrator import GeometryOrchestrator

def test_geometry_performance():
    orchestrator = GeometryOrchestrator()
    
    # Create a complex grid of rooms (10x10 = 100 rooms)
    # Each room is 5000x5000 mm
    walls = []
    for i in range(11):
        # Vertical walls
        walls.append(((i * 5000, 0), (i * 5000, 50000)))
        # Horizontal walls
        walls.append(((0, i * 5000), (50000, i * 5000)))
        
    start_time = time.time()
    data = {"walls": walls}
    result = orchestrator.analyze_spatial_structure(data)
    end_time = time.time()
    
    duration = end_time - start_time
    print(f"\nPhase 22 Performance: Processed {len(result.room_data)} rooms in {duration:.4f}s")
    
    assert len(result.room_data) == 100
    assert duration < 2.0 # Should be well under 2 seconds for 100 rooms
