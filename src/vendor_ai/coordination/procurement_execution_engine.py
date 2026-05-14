from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import InstallationTask, CollaborationTrace, SiteReadinessReport, ProcurementEscalation
import uuid

class InstallationCoordinationEngine:
    def coordinate_installations(self, session_id: str, items: List[Dict[str, Any]]) -> List[InstallationTask]:
        """
        Coordinates installation contractors and task prerequisites.
        """
        tasks = []
        for item in items:
            category = item.get("category", "").upper()
            prereqs = []
            if category == "FURNITURE":
                prereqs = ["FLOORING_DONE"]
            elif category == "LIGHTING":
                prereqs = ["CEILING_DONE"]
                
            tasks.append(InstallationTask(
                item_id=item["id"],
                contractor_id=item.get("contractor_id", "C_DEFAULT"),
                prerequisites=prereqs,
                scheduled_start="2026-06-10T09:00:00",
                estimated_duration_hours=4
            ))
        return tasks

class SiteReadinessEngine:
    def verify_readiness(self, site_id: str, categories: List[str], site_status: Dict[str, Any]) -> SiteReadinessReport:
        """
        Verifies if the site is ready for specific product categories.
        """
        category_readiness = {}
        blockers = []
        is_ready = True
        
        for cat in categories:
            cat_upper = cat.upper()
            ready = True
            if cat_upper == "FURNITURE" and not site_status.get("painting_done"):
                ready = False
                blockers.append("Painting not completed for Furniture installation.")
            elif cat_upper == "FLOORING" and not site_status.get("civil_done"):
                ready = False
                blockers.append("Civil work / Screeding not completed for Flooring.")
                
            category_readiness[cat_upper] = ready
            if not ready:
                is_ready = False
                
        return SiteReadinessReport(
            site_id=site_id,
            is_ready=is_ready,
            category_readiness=category_readiness,
            blockers=blockers
        )

class DelayRiskEngine:
    def analyze_operational_risks(self, session_id: str, items: List[Dict[str, Any]], lead_times: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Detects operational risks like transport delays or customs bottlenecks.
        """
        risks = []
        for lt in lead_times:
            if lt.get("is_imported") and lt.get("total_estimated_days", 0) > 45:
                risks.append({
                    "item_id": lt["item_id"],
                    "risk_type": "CUSTOMS_DELAY",
                    "severity": "HIGH",
                    "description": "Imported product facing high risk of customs delay."
                })
        return risks

class ProcurementEscalationEngine:
    def trigger_escalation(self, session_id: str, reason: str, severity: str, impacted_items: List[str]) -> ProcurementEscalation:
        """
        Triggers a procurement escalation for critical delays or conflicts.
        """
        return ProcurementEscalation(
            id=f"ESC_{uuid.uuid4().hex[:6]}",
            severity=severity,
            reason=reason,
            impacted_milestones=impacted_items,
            assigned_to="PROCUREMENT_MANAGER"
        )
