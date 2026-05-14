from typing import List, Dict, Any, Optional
from datetime import datetime
from .recommendation_models import (
    ArchitecturalRecommendation, RecommendationAnalysisReport, 
    RecommendationCategory, ImpactPrediction
)
from .layout_optimizer import LayoutOptimizer
from .circulation_advisor import CirculationAdvisor
from .accessibility_advisor import AccessibilityAdvisor
from .zoning_advisor import ZoningAdvisor
from .recommendation_ranker import RecommendationRanker
from src.compliance.realtime.compliance_models import RealtimeComplianceReport

class RecommendationOrchestrator:
    """
    Main orchestrator for generating ranked architectural recommendations.
    Coordinates specialized advisors and ranks their output.
    """
    def __init__(self):
        self.layout_opt = LayoutOptimizer()
        self.circulation_adv = CirculationAdvisor()
        self.accessibility_adv = AccessibilityAdvisor()
        self.zoning_adv = ZoningAdvisor()
        self.ranker = RecommendationRanker()

    def analyze_design(self, session_id: str, geometry: Dict[str, Any], topology: List[Dict[str, Any]], compliance_report: Optional[RealtimeComplianceReport] = None) -> RecommendationAnalysisReport:
        """
        Runs full analysis and returns a ranked report of recommendations.
        """
        all_recs: List[ArchitecturalRecommendation] = []
        
        # 1. Layout Analysis
        rooms = self._extract_rooms(geometry, topology)
        all_recs.extend(self.layout_opt.suggest_improvements(session_id, rooms))
        
        # 2. Circulation Analysis
        all_recs.extend(self.circulation_adv.suggest_improvements(session_id, topology))
        
        # 3. Accessibility Analysis
        elements = self._extract_elements(geometry)
        all_recs.extend(self.accessibility_adv.suggest_improvements(session_id, elements))
        
        # 4. Zoning Analysis
        all_recs.extend(self.zoning_adv.suggest_improvements(session_id, topology))
        
        # 5. Compliance-based recommendations (from existing compliance engine results)
        if compliance_report:
            all_recs.extend(self._convert_violations_to_recs(session_id, compliance_report))
            
        # 6. Rank and Sort
        ranked_recs = self.ranker.rank_recommendations(all_recs)
        
        # 7. Generate Summary
        summary = f"Detected {len(ranked_recs)} improvement opportunities. "
        if ranked_recs:
            summary += f"Top priority: {ranked_recs[0].title}."
            
        overall_potential = sum(r.rank_score for r in ranked_recs) / (len(ranked_recs) if ranked_recs else 1)
        
        return RecommendationAnalysisReport(
            session_id=session_id,
            summary=summary,
            recommendations=ranked_recs,
            overall_improvement_potential=min(1.0, overall_potential)
        )

    def _extract_rooms(self, geometry: Dict[str, Any], topology: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # Simplified extraction logic
        rooms = []
        for rel in topology:
            if rel.get("type") == "ROOM":
                rooms.append(rel)
        return rooms

    def _extract_elements(self, geometry: Dict[str, Any]) -> List[Dict[str, Any]]:
        # Placeholder for element extraction
        return geometry.get("openings", [])

    def _convert_violations_to_recs(self, session_id: str, report: Any) -> List[ArchitecturalRecommendation]:
        recs = []
        import uuid
        
        # Handle both Pydantic model and raw dict
        violations = []
        if hasattr(report, "active_violations"):
            violations = report.active_violations
        elif isinstance(report, dict):
            violations = report.get("active_violations", [])
            
        for v in violations:
            # v could be a dict or a model too
            v_id = v.violation_id if hasattr(v, "violation_id") else v.get("violation_id", "UNK")
            v_rule = v.rule_id if hasattr(v, "rule_id") else v.get("rule_id", "UNK")
            v_severity = v.severity if hasattr(v, "severity") else v.get("severity", "MEDIUM")
            v_msg = v.message if hasattr(v, "message") else v.get("message", "Violation detected")
            v_elements = v.affected_elements if hasattr(v, "affected_elements") else v.get("affected_elements", [])

            recs.append(ArchitecturalRecommendation(
                recommendation_id=str(uuid.uuid4()),
                session_id=session_id,
                category=RecommendationCategory.COMPLIANCE,
                priority=v_severity,
                rank_score=0.9 if v_severity in ["HIGH", "CRITICAL"] else 0.6,
                title=f"Resolve {v_rule}",
                problem_detected=v_msg,
                description=f"Automated fix for compliance violation: {v_rule}",
                affected_elements=v_elements,
                suggested_modification={}, 
                expected_improvement="Full compliance with architectural standards.",
                impact=ImpactPrediction(compliance_gain=0.8, risk_reduction=0.7),
                confidence_score=1.0
            ))
        return recs
