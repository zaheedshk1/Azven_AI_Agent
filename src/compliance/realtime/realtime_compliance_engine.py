from typing import List, Dict, Any, Optional
from datetime import datetime
from .compliance_models import (
    ComplianceViolation, RealtimeComplianceReport, 
    IncrementalComplianceResult, RoomRiskScore
)
from .affected_zone_detector import AffectedZoneDetector
from .live_rule_executor import LiveRuleExecutor
from .risk_score_engine import RiskScoreEngine
from src.design_studio_ai.sync.sync_models import SyncUpdate

class RealtimeComplianceEngine:
    """
    Main engine for real-time architectural compliance monitoring.
    Coordinates incremental validation, risk scoring, and violation tracking.
    """
    def __init__(self):
        self.detector = AffectedZoneDetector()
        self.executor = LiveRuleExecutor()
        self.risk_engine = RiskScoreEngine()
        
        # Internal state: session_id -> {room_id -> List[ComplianceViolation]}
        self.active_violations: Dict[str, Dict[str, List[ComplianceViolation]]] = {}
        # session_id -> context
        self.session_contexts: Dict[str, Dict[str, Any]] = {}

    def set_session_context(self, session_id: str, context: Dict[str, Any]):
        self.session_contexts[session_id] = context

    def process_incremental_update(self, update: SyncUpdate, topology: List[Dict[str, Any]], current_geometry: Dict[str, Any]) -> IncrementalComplianceResult:
        """
        Runs incremental validation on zones affected by the update.
        """
        session_id = update.session_id
        context = self.session_contexts.get(session_id, {"jurisdiction": "NBC"})
        
        # 1. Identify affected zones (rooms)
        affected_rooms = self.detector.detect_affected_zones(update, topology)
        
        # 2. Re-validate affected rooms
        if session_id not in self.active_violations:
            self.active_violations[session_id] = {}
            
        new_violations_list = []
        resolved_violation_ids = []
        
        # Helper to get room data from geometry (simplified)
        # In a real system, we'd have a RoomExtractor or use the Geometry Engine's output
        for room_id in affected_rooms:
            # Placeholder for extracting room properties like width, area, etc.
            # For Phase 23.3, we simulate this extraction
            room_data = self._simulate_room_extraction(room_id, current_geometry)
            
            # Record old violation IDs to detect resolution
            old_ids = [v.violation_id for v in self.active_violations[session_id].get(room_id, [])]
            
            # Validate
            room_violations = self.executor.validate_room(session_id, room_data, context)
            
            # Update active violations
            self.active_violations[session_id][room_id] = room_violations
            new_violations_list.extend(room_violations)
            
            # Resolution detection
            new_ids = [v.violation_id for v in room_violations]
            for oid in old_ids:
                if oid not in new_ids:
                    resolved_violation_ids.append(oid)

        # 3. Compile full report
        report = self.generate_report(session_id)
        
        return IncrementalComplianceResult(
            session_id=session_id,
            affected_zones=list(affected_rooms),
            new_violations=new_violations_list,
            resolved_violations=resolved_violation_ids,
            current_report=report
        )

    def generate_report(self, session_id: str) -> RealtimeComplianceReport:
        """Generates a complete compliance report for the session."""
        session_violations = self.active_violations.get(session_id, {})
        
        flat_violations = []
        room_scores = []
        
        for room_id, violations in session_violations.items():
            flat_violations.extend(violations)
            room_scores.append(self.risk_engine.calculate_room_score(room_id, violations))
            
        overall_score = self.risk_engine.calculate_overall_score(room_scores)
        
        return RealtimeComplianceReport(
            session_id=session_id,
            overall_risk_score=overall_score,
            active_violations=flat_violations,
            room_risk_scores=room_scores
        )

    def _simulate_room_extraction(self, room_id: str, geometry: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulates extracting room properties from raw geometry for validation.
        In production, this would use Phase 22 Geometry Engine outputs.
        """
        # Mocking extraction based on room_id for testing
        if "BEDROOM" in room_id.upper():
            return {"id": room_id, "width": 2800, "area": 9.0, "type": "BEDROOM"}
        elif "CORRIDOR" in room_id.upper():
            return {"id": room_id, "width": 900, "type": "CIRCULATION"}
        return {"id": room_id, "width": 3000, "area": 12.0}
