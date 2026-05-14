from typing import List, Dict, Any, Tuple
from ..ontology.room_types import RoomType
from ..models.semantic_models import RoomClassificationResult, SemanticTrace, SemanticReasoningStep

class RoomClassifier:
    """
    Classifies architectural rooms into interior semantic types.
    Uses geometry, adjacency, and features for inference.
    """
    
    def classify_room(self, room_id: str, geometry: Dict[str, Any], topology: List[Dict[str, Any]]) -> RoomClassificationResult:
        reasoning_steps = []
        scores: Dict[RoomType, float] = {t: 0.0 for t in RoomType}
        
        area = geometry.get("area", 0)
        is_closed = geometry.get("is_closed", False)
        adjacencies = self._get_adjacencies(room_id, topology)
        bounds = geometry.get("bounds", [0, 0, 0, 0])
        width = bounds[2] - bounds[0]
        height = bounds[3] - bounds[1]
        aspect_ratio = max(width, height) / min(width, height) if min(width, height) > 0 else 1.0
        
        # 1. Area Based Heuristics
        if 8 <= area <= 15:
            scores[RoomType.BEDROOM] += 0.3
            reasoning_steps.append(SemanticReasoningStep(
                description="Standard bedroom area detected",
                evidence=[f"Area: {area} sqm"],
                confidence_impact=0.3
            ))
        elif 15 < area <= 30:
            scores[RoomType.MASTER_BEDROOM] += 0.4
            scores[RoomType.LIVING_ROOM] += 0.2
            reasoning_steps.append(SemanticReasoningStep(
                description="Large room area detected, likely Master Bedroom or Living",
                evidence=[f"Area: {area} sqm"],
                confidence_impact=0.4
            ))
        elif 2 <= area <= 6:
            scores[RoomType.TOILET] += 0.5
            scores[RoomType.UTILITY_AREA] += 0.2
            reasoning_steps.append(SemanticReasoningStep(
                description="Small room area detected, typical for utility or hygiene",
                evidence=[f"Area: {area} sqm"],
                confidence_impact=0.5
            ))
            
        # 2. Adjacency Based Heuristics
        for adj_type in adjacencies:
            if adj_type == "KITCHEN":
                scores[RoomType.DINING_ROOM] += 0.4
                scores[RoomType.UTILITY_AREA] += 0.3
            if adj_type == "BEDROOM" or adj_type == "MASTER_BEDROOM":
                scores[RoomType.TOILET] += 0.3
                scores[RoomType.WALK_IN_WARDROBE] += 0.4
        
        # 3. Shape Based Heuristics
        if aspect_ratio > 3.0:
            scores[RoomType.CORRIDOR] += 0.6
            reasoning_steps.append(SemanticReasoningStep(
                description="Elongated shape detected",
                evidence=[f"Aspect Ratio: {aspect_ratio:.2f}"],
                confidence_impact=0.6
            ))

        # Determine best fit
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        predicted_type, confidence = sorted_scores[0]
        
        if confidence == 0:
            predicted_type = RoomType.UNKNOWN
            
        trace = SemanticTrace(
            room_id=room_id,
            classification=predicted_type,
            confidence=min(confidence, 1.0),
            reasoning_steps=reasoning_steps
        )
        
        return RoomClassificationResult(
            room_id=room_id,
            predicted_type=predicted_type,
            confidence=min(confidence, 1.0),
            alternatives={k: v for k, v in sorted_scores[1:4] if v > 0},
            trace=trace
        )

    def _get_adjacencies(self, room_id: str, topology: List[Dict[str, Any]]) -> List[str]:
        # Simple extraction from topology graph
        adj = []
        for edge in topology:
            if edge.get("room_a") == room_id:
                adj.append(edge.get("type_b", "UNKNOWN"))
            elif edge.get("room_b") == room_id:
                adj.append(edge.get("type_a", "UNKNOWN"))
        return adj
