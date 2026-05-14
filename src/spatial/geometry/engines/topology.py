import networkx as nx
from typing import List, Dict, Any, Tuple
from shapely.geometry import Polygon, LineString, MultiLineString, Point
from ..core.precision import PrecisionToleranceSystem

class SpatialTopologyGraph:
    """
    Builds and manages the spatial topology graph of a building.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)
        self.graph = nx.Graph()

    def build_graph(self, rooms: Dict[str, Polygon], openings: List[Dict[str, Any]] = None):
        """Builds a graph where nodes are rooms and edges are adjacencies."""
        self.graph.clear()
        
        # Add room nodes
        for room_id, poly in rooms.items():
            self.graph.add_node(room_id, polygon=poly, centroid=poly.centroid)
            
        # Add adjacency edges based on shared boundaries
        room_ids = list(rooms.keys())
        for i in range(len(room_ids)):
            for j in range(i + 1, len(room_ids)):
                id1, id2 = room_ids[i], room_ids[j]
                poly1, poly2 = rooms[id1], rooms[id2]
                
                # Check for shared boundary
                if poly1.touches(poly2) or poly1.intersects(poly2):
                    intersection = poly1.intersection(poly2)
                    if isinstance(intersection, (LineString, MultiLineString)) or intersection.length > self.precision.tolerance:
                        self.graph.add_edge(id1, id2, type="SHARED_WALL", length=intersection.length)
        
        # Add opening connections (doors/windows)
        if openings:
            for opening in openings:
                # Find which rooms this opening connects
                connected_rooms = self._find_rooms_for_opening(opening, rooms)
                if len(connected_rooms) == 2:
                    r1, r2 = connected_rooms
                    if self.graph.has_edge(r1, r2):
                        self.graph[r1][r2]["type"] = opening.get("type", "OPENING")
                        self.graph[r1][r2]["opening_id"] = opening.get("id")
                    else:
                        self.graph.add_edge(r1, r2, type=opening.get("type", "OPENING"), opening_id=opening.get("id"))

    def _find_rooms_for_opening(self, opening: Dict[str, Any], rooms: Dict[str, Polygon]) -> List[str]:
        """Identifies rooms adjacent to a given opening."""
        # Openings are usually segments or points
        op_geom = opening.get("geometry")
        if not op_geom: return []
        
        # If geometry is symbolic (e.g. points), convert to Shapely
        if isinstance(op_geom, list):
            op_shape = LineString(op_geom) if len(op_geom) > 1 else Point(op_geom[0])
        else:
            op_shape = op_geom
            
        adjacent = []
        for room_id, poly in rooms.items():
            if poly.distance(op_shape) < self.precision.tolerance * 5: # Small buffer for openings
                adjacent.append(room_id)
        return adjacent[:2]

    def get_adjacencies(self, room_id: str) -> List[Dict[str, Any]]:
        """Returns all rooms adjacent to the given room."""
        if room_id not in self.graph: return []
        
        adjacencies = []
        for neighbor in self.graph.neighbors(room_id):
            edge_data = self.graph.get_edge_data(room_id, neighbor)
            adjacencies.append({
                "room_id": neighbor,
                "connection_type": edge_data.get("type"),
                "shared_length": edge_data.get("length", 0)
            })
        return adjacencies
