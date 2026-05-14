from typing import List, Dict, Any
from datetime import datetime
import uuid
from src.client_ai.spatial.models.spatial_requirement_models import SpatialReasoningTrace
from src.client_ai.spatial.engine.room_sizing_engine import RoomSizingEngine, AdjacencyEngine
from src.client_ai.spatial.engine.lifestyle_zoning_engine import LifestyleZoningEngine, CirculationPreferenceEngine
from src.client_ai.spatial.engine.activity_room_mapper import ActivityRoomMapper, AccessibilityEngine

class SpatialRequirementService:
    """Central service for transforming lifestyle intent into spatial requirements."""

    def __init__(self):
        self.sizing_engine = RoomSizingEngine()
        self.adjacency_engine = AdjacencyEngine()
        self.zoning_engine = LifestyleZoningEngine()
        self.circulation_engine = CirculationPreferenceEngine()
        self.activity_mapper = ActivityRoomMapper()
        self.accessibility_engine = AccessibilityEngine()

    def analyze_spatial_needs(self, client_intelligence: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full spatial planning analysis based on client intelligence.
        """
        profile = client_intelligence.get("profile", {})
        intent = client_intelligence.get("intent", {})
        activities = client_intelligence.get("activities", {}).get("activities", [])
        intents_list = [intent.get("primary_intent")] + intent.get("secondary_intents", [])

        # 1. Activity to Room Mapping
        mapped_rooms = self.activity_mapper.map_activities_to_rooms(activities)
        
        # 2. Room Sizing
        room_requirements = self.sizing_engine.calculate_sizes(profile, intents_list)
        
        # 3. Adjacencies
        adjacencies = self.adjacency_engine.infer_adjacencies(intents_list, profile.get("family", {}))
        
        # 4. Zoning
        zoning_plan = self.zoning_engine.infer_zoning(profile, intents_list)
        
        # 5. Transition Spaces
        transition_spaces = self.zoning_engine.infer_transition_spaces(zoning_plan)

        # 6. Workflows
        workflows = self.sizing_engine.infer_workflows(intents_list, profile)

        # 7. Circulation
        circulation = self.circulation_engine.infer_circulation(intents_list, profile.get("family", {}))
        
        # 8. Accessibility
        accessibility = self.accessibility_engine.infer_accessibility_constraints(profile.get("family", {}))

        # 9. Build Traces
        traces = self._build_traces(
            reqs=room_requirements, 
            zoning=zoning_plan, 
            circulation=circulation, 
            accessibility=accessibility,
            workflows=workflows,
            transitions=transition_spaces
        )

        return {
            "mapped_rooms": mapped_rooms,
            "room_requirements": [r.model_dump() for r in room_requirements],
            "adjacencies": adjacencies,
            "zoning_plan": zoning_plan.model_dump(),
            "transition_spaces": [t.model_dump() for t in transition_spaces],
            "workflows": [w.model_dump() for w in workflows],
            "circulation": circulation,
            "accessibility_constraints": accessibility,
            "traces": [t.model_dump() for t in traces]
        }

    def _build_traces(self, **kwargs) -> List[SpatialReasoningTrace]:
        traces = []
        now = datetime.now().isoformat()
        
        # Sizing trace
        if "reqs" in kwargs:
            traces.append(SpatialReasoningTrace(
                id=str(uuid.uuid4()),
                decision_type="SIZING",
                logic=[f"{r.room_type}: {', '.join(r.reasoning)}" for r in kwargs["reqs"]],
                impacted_spaces=[r.room_type for r in kwargs["reqs"]],
                timestamp=now
            ))
            
        # Zoning trace
        if "zoning" in kwargs:
            traces.append(SpatialReasoningTrace(
                id=str(uuid.uuid4()),
                decision_type="ZONING",
                logic=[f"Method: {s['method']} intensity: {s['intensity']}" for s in kwargs["zoning"].separation_requirements],
                impacted_spaces=[room for zone in kwargs["zoning"].zones.values() for room in zone],
                timestamp=now
            ))

        # Circulation & Accessibility trace
        logic = []
        if "circulation" in kwargs:
            logic.append(f"Circulation type: {kwargs['circulation']['type']}")
        if "accessibility" in kwargs:
            logic.extend([f"Constraint: {c}" for c in kwargs["accessibility"]])
            
        traces.append(SpatialReasoningTrace(
            id=str(uuid.uuid4()),
            decision_type="CIRCULATION",
            logic=logic,
            impacted_spaces=["ALL_CORRIDORS", "ENTRY_POINTS"],
            timestamp=now
        ))

        # Workflows trace
        if "workflows" in kwargs:
            traces.append(SpatialReasoningTrace(
                id=str(uuid.uuid4()),
                decision_type="WORKFLOW",
                logic=[f"{w.name}: {w.description}" for w in kwargs["workflows"]],
                impacted_spaces=[r for w in kwargs["workflows"] for r in w.rooms],
                timestamp=now
            ))

        # Transition trace
        if "transitions" in kwargs:
            traces.append(SpatialReasoningTrace(
                id=str(uuid.uuid4()),
                decision_type="TRANSITION",
                logic=[f"{t.type}: {t.reason}" for t in kwargs["transitions"]],
                impacted_spaces=[t.type for t in kwargs["transitions"]],
                timestamp=now
            ))

        return traces

# Global singleton
spatial_requirement_service = SpatialRequirementService()
