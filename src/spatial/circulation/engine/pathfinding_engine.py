from typing import List, Dict, Any, Optional

class PathfindingEngine:
    """
    Graph-based pathfinding for symbolic architectural layouts.
    """
    def find_path(self, start_node: str, end_node: str, graph: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
        """
        Simple BFS to find the shortest path in the symbolic graph.
        graph format: {"R1": [{"to": "R2", "dist": 5000}, {"to": "R3", "dist": 3000}]}
        """
        if start_node not in graph:
            return {"nodes": [], "distance": 0, "found": False}
        
        queue = [(start_node, [start_node], 0)]
        visited = {start_node}
        
        while queue:
            current, path, dist = queue.pop(0)
            if current == end_node:
                return {"nodes": path, "distance": dist, "found": True}
            
            for edge in graph.get(current, []):
                neighbor = edge["to"]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor], dist + edge["dist"]))
                    
        return {"nodes": [], "distance": 0, "found": False}

    def detect_dead_ends(self, graph: Dict[str, List[Dict[str, Any]]], exit_nodes: List[str]) -> List[str]:
        dead_ends = []
        for node in graph:
            if node in exit_nodes: continue
            # If no path to any exit node, it's a dead end
            can_reach_exit = any(self.find_path(node, ex, graph)["found"] for ex in exit_nodes)
            if not can_reach_exit:
                dead_ends.append(node)
        return dead_ends
