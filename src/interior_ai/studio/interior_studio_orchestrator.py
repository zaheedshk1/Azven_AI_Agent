import time
from typing import List, Dict, Any, Optional
from .interior_session_manager import InteriorSessionManager
from .risk_dashboard_engine import RiskDashboardEngine
from ..services.interior_semantic_service import InteriorSemanticService
from ..services.furniture_intelligence_service import FurnitureIntelligenceService
from ..services.style_intelligence_service import StyleIntelligenceService
from ..services.boq_intelligence_service import BOQIntelligenceService
from ..recommendations.recommendation_orchestrator import InteriorRecommendationOrchestrator
from ..models.studio_models import InteriorStudioSession, InteriorStudioTrace
from ..models.interior_models import InteriorRoomState, FurnitureLayout
from ..ontology.style_types import InteriorStyle
from ..models.boq_models import BudgetTier

class InteriorStudioOrchestrator:
    """
    Central orchestrator for Autonomous Interior AI Studio.
    Unifies semantics, furniture, style, and BOQ intelligence.
    """
    def __init__(self):
        self.sessions = InteriorSessionManager()
        self.semantics = InteriorSemanticService()
        self.furniture = FurnitureIntelligenceService()
        self.style = StyleIntelligenceService()
        self.boq = BOQIntelligenceService()
        self.risks = RiskDashboardEngine()
        self.recommend_engine = InteriorRecommendationOrchestrator()
        
        self.traces: List[InteriorStudioTrace] = []

    def start_session(self, project_id: str) -> InteriorStudioSession:
        return self.sessions.start_session(project_id)

    def analyze_studio_state(self, session_id: str, elements: List[Dict[str, Any]], rooms: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Performs a full autonomous analysis of the current interior studio state.
        """
        start_time = time.time()
        session = self.sessions.get_session(session_id)
        if not session:
            return {"error": "Invalid session"}

        # 1. Semantic Analysis
        geometry_data = {"rooms": rooms}
        topology = [] 
        semantic_data = self.semantics.analyze_session(session_id, geometry_data, topology)
        
        # 2. Furniture & Layout Analysis
        room_geo = rooms[0] if rooms else {"bounds": [0, 0, 5000, 5000]}
        furniture_analysis = self.furniture.analyze_layout(session_id, elements, room_geo)
        
        # 3. Style Intelligence
        style_analysis = self.style.analyze_style(elements)
        
        # 4. Recommendation & Scoring Engine (Phase 24.8)
        # Create a symbolic room state for the recommendation engine
        mock_room_state = InteriorRoomState(
            room_id=rooms[0].get("id", "ROOM_1") if rooms else "ROOM_1",
            room_type=rooms[0].get("room_type", "LIVING_ROOM") if rooms else "LIVING_ROOM",
            functions=[],
            activities=[],
            layout=FurnitureLayout(room_id="ROOM_1", items=[], style=session.target_style or InteriorStyle.MODERN),
            is_private=False,
            area_sqm=rooms[0].get("area_sqm", 25.0) if rooms else 25.0,
            proportions={"length": 5.0, "width": 5.0, "ratio": 1.0},
            adjacencies=[],
            metadata={
                "materials": [e.get("metadata", {}).get("material", "PAINT") for e in elements],
                "lighting": {"has_ambient": True},
                "min_path_width_mm": 1000, # In reality, extract from circulation engine
                "colors": [e.get("metadata", {}).get("color", "WHITE") for e in elements]
            }
        )
        tier = session.target_budget or BudgetTier.MID_RANGE
        rec_report = self.recommend_engine.generate_full_report(mock_room_state, tier)
        
        # 5. BOQ & Cost Intelligence
        project_boq = self.boq.generate_boq(session.project_id, rooms, tier)
        
        # 6. Risk Calculation
        processed_elements = []
        for e in elements:
            e_with_risk = e.copy()
            processed_elements.append(e_with_risk)

        context = {
            "style_consistency": style_analysis["luxury_score"],
            "style_violations": style_analysis.get("conflicts", []),
            "current_cost": project_boq.grand_total,
            "target_budget_value": 1000000.0 
        }
        risk_scores = self.risks.calculate_risks(processed_elements, context)
        
        result = {
            "session_id": session_id,
            "semantic_analysis": semantic_data.model_dump(),
            "furniture_analysis": furniture_analysis,
            "style_analysis": style_analysis,
            "design_scores": rec_report.current_scores.model_dump(),
            "recommendations": [r.model_dump() for r in rec_report.recommendations],
            "boq_summary": {
                "total_cost": project_boq.grand_total,
                "material_cost": project_boq.total_material_cost,
                "labor_cost": project_boq.total_labor_cost
            },
            "risk_scores": [r.model_dump() for r in risk_scores],
            "timestamp": time.time()
        }
        
        # Record Trace
        duration_ms = (time.time() - start_time) * 1000
        trace = InteriorStudioTrace(
            session_id=session_id,
            operation="STUDIO_ANALYZE",
            input_data={"element_count": len(elements)},
            output_data={"total_cost": project_boq.grand_total},
            duration_ms=duration_ms
        )
        self.traces.append(trace)
        
        return result

    def update_session_targets(self, session_id: str, style: Optional[InteriorStyle] = None, budget: Optional[BudgetTier] = None):
        self.sessions.update_session(session_id, target_style=style, target_budget=budget)

    def get_session_traces(self, session_id: str) -> List[InteriorStudioTrace]:
        return [t for t in self.traces if t.session_id == session_id]
