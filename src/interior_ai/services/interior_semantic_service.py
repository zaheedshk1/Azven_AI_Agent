from typing import List, Dict, Any
from ..semantic.room_classifier import RoomClassifier
from ..semantic.function_inference import FunctionInference
from ..semantic.activity_mapper import ActivityMapper
from ..semantic.furniture_mapper import FurnitureMapper
from ..ontology.adjacency_rules import InteriorAdjacencyRules
from ..models.semantic_models import InteriorSemanticAnalysis, RoomClassificationResult

class InteriorSemanticService:
    """
    Coordinates semantic analysis of interior spaces.
    """
    
    def __init__(self):
        self.classifier = RoomClassifier()
        self.function_inference = FunctionInference()
        self.activity_mapper = ActivityMapper()
        self.furniture_mapper = FurnitureMapper()

    def analyze_session(self, session_id: str, geometry_data: Dict[str, Any], topology: List[Dict[str, Any]]) -> InteriorSemanticAnalysis:
        classifications = []
        rooms = geometry_data.get("rooms", []) or geometry_data.get("spaces", [])
        
        # If no explicit rooms list, try to infer from walls (simplified for semantic phase)
        # In a real scenario, we'd use the Geometry Intelligence Engine
        
        for room in rooms:
            room_id = room.get("id")
            result = self.classifier.classify_room(room_id, room, topology)
            classifications.append(result)
            
        # Adjacency verdicts
        adjacency_verdicts = []
        for edge in topology:
            room_a_id = edge.get("room_a")
            room_b_id = edge.get("room_b")
            
            # Find classified types
            type_a = next((c.predicted_type for c in classifications if c.room_id == room_a_id), None)
            type_b = next((c.predicted_type for c in classifications if c.room_id == room_b_id), None)
            
            if type_a and type_b:
                status = InteriorAdjacencyRules.get_status(type_a, type_b)
                adjacency_verdicts.append({
                    "pair": [room_a_id, room_b_id],
                    "types": [type_a, type_b],
                    "status": status
                })

        return InteriorSemanticAnalysis(
            session_id=session_id,
            classifications=classifications,
            adjacency_verdicts=adjacency_verdicts,
            overall_usability_score=self._calculate_usability(adjacency_verdicts)
        )

    def _calculate_usability(self, verdicts: List[Dict[str, Any]]) -> float:
        if not verdicts: return 1.0
        
        score = 100.0
        for v in verdicts:
            if v["status"] == "DISCOURAGED":
                score -= 15
            elif v["status"] == "RECOMMENDED":
                score += 5
        
        return max(0.0, min(100.0, score))
