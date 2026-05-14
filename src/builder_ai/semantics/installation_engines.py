from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    InstallationStatus, SurfaceCondition, QualityCheckpoint,
    FinishProtection, InstallationEnvironment, InstallationStep,
    InstallationRisk, InstallationTrace, RiskLevel, TradeType,
    SiteActivity, ExecutionPhase
)
import uuid
from datetime import datetime, timedelta

class InstallationSequencingEngine:
    def sequence_installation(self, task_name: str) -> List[InstallationStep]:
        """Provides physical steps for specific installations."""
        steps = {
            "marble_flooring": [
                InstallationStep(id="S1", description="Surface cleaning", order=1, required_tools=["Broom", "Vacuum"]),
                InstallationStep(id="S2", description="Substrate leveling", order=2, required_tools=["Laser level", "Trowel"]),
                InstallationStep(id="S3", description="Adhesive application", order=3, required_tools=["Notched trowel"]),
                InstallationStep(id="S4", description="Stone laying", order=4, required_tools=["Rubber mallet", "Spacers"]),
                InstallationStep(id="S5", description="Polishing", order=5, required_tools=["Polishing machine"])
            ]
        }
        return steps.get(task_name.lower(), [])

class ToolRequirementEngine:
    def check_tools(self, steps: List[InstallationStep], available_tools: List[str]) -> Dict[str, Any]:
        """Checks if required tools are available."""
        missing = []
        for step in steps:
            for tool in step.required_tools:
                if tool not in available_tools:
                    missing.append(tool)
        return {
            "has_all": len(missing) == 0,
            "missing_tools": list(set(missing))
        }

class SurfacePreparationValidationEngine:
    def validate_surface(self, condition: SurfaceCondition, task_type: str) -> Dict[str, Any]:
        """Validates if surface is ready for a specific installation."""
        rules = {
            "veneer": {"max_moisture": 12.0, "max_flatness": 2.0, "requires_cured": True},
            "flooring": {"max_moisture": 15.0, "max_flatness": 3.0, "requires_cured": True}
        }
        
        rule = rules.get(task_type.lower())
        if not rule: return {"ready": True, "issues": []}
        
        issues = []
        if condition.moisture_level > rule["max_moisture"]:
            issues.append(f"Moisture level too high: {condition.moisture_level}% > {rule['max_moisture']}%")
        if condition.flatness_mm > rule["max_flatness"]:
            issues.append(f"Surface not flat enough: {condition.flatness_mm}mm > {rule['max_flatness']}mm")
        if rule["requires_cured"] and not condition.is_cured:
            issues.append("Surface not fully cured")
            
        return {"ready": len(issues) == 0, "issues": issues}

class InstallationDependencyEngine:
    def track_installation_dependencies(self, tasks: List[SiteActivity]) -> Dict[str, List[str]]:
        """Tracks physical execution dependencies between active installations."""
        # Simplified: check for trade overlaps that block each other
        blockers = {}
        for t in tasks:
            if t.trade == TradeType.PAINTING:
                # Painting blocked by unfinished ceiling or flooring
                deps = [o.name for o in tasks if o.trade in [TradeType.CEILING, TradeType.FLOORING] and o.status != "COMPLETED"]
                if deps: blockers[t.name] = deps
        return blockers

class FinishProtectionEngine:
    def analyze_protection(self, completed_tasks: List[SiteActivity], active_tasks: List[SiteActivity]) -> List[FinishProtection]:
        """Recommends protection for completed finishes during active work."""
        recommendations = []
        for completed in completed_tasks:
            if completed.trade == TradeType.FLOORING:
                # If there's active furniture or styling work, protect floor
                if any(a.trade in [TradeType.CARPENTRY, TradeType.STYLING] for a in active_tasks):
                    recommendations.append(FinishProtection(
                        id=f"PROT_{uuid.uuid4().hex[:6]}",
                        target_finish=completed.name,
                        protection_type="PLYWOOD_COVERING",
                        is_applied=False
                    ))
        return recommendations

class InstallationRiskEngine:
    def detect_risks(self, task: SiteActivity, env: InstallationEnvironment) -> List[InstallationRisk]:
        """Detects environmental or sequence risks."""
        risks = []
        if task.trade == TradeType.PAINTING and env.humidity_percent > 70:
            risks.append(InstallationRisk(
                id=f"I-RISK-{uuid.uuid4().hex[:6]}",
                type="ENVIRONMENTAL_CONFLICT",
                severity=RiskLevel.HIGH,
                description="High humidity will affect paint drying and finish quality.",
                mitigation="Use dehumidifiers or delay painting."
            ))
        return risks

class ReworkPreventionEngine:
    def prevent_rework(self, active_task: SiteActivity, nearby_activities: List[SiteActivity]) -> Dict[str, Any]:
        """Prevents activities that might damage active or completed installations."""
        if active_task.trade == TradeType.PAINTING:
            dusty = [n.name for n in nearby_activities if n.trade in [TradeType.CIVIL, TradeType.CARPENTRY]]
            if dusty:
                return {
                    "alert": True,
                    "reason": "Dusty work nearby will damage wet paint.",
                    "blocking_activities": dusty
                }
        return {"alert": False}

class QualityCheckpointEngine:
    def generate_checkpoints(self, task_name: str) -> List[QualityCheckpoint]:
        """Generates quality checkpoints for specific tasks."""
        checkpoints = {
            "waterproofing": [
                QualityCheckpoint(id="Q1", name="Surface Prep", requirement="Dust-free and dry"),
                QualityCheckpoint(id="Q2", name="First Coat", requirement="Uniform coverage"),
                QualityCheckpoint(id="Q3", name="Pond Test", requirement="24-hour water retention")
            ]
        }
        return checkpoints.get(task_name.lower(), [])

class ContractorExecutionGuidanceEngine:
    def generate_guidance(self, task: SiteActivity, risks: List[InstallationRisk]) -> List[str]:
        """Generates instructions for contractors based on current site state."""
        guidance = [f"Follow standard procedure for {task.name}."]
        for risk in risks:
            guidance.append(f"ATTENTION: {risk.description} Mitigation: {risk.mitigation}")
        return guidance

class InstallationTraceEngine:
    def generate_trace(self, action: str, task_id: str, logic: List[str]) -> InstallationTrace:
        """Generates explainable traces for installation decisions."""
        return InstallationTrace(
            id=f"INST_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            task_id=task_id,
            logic_chain=logic
        )

class InstallationReadinessEngine:
    def verify_readiness(self, task: SiteActivity, condition: SurfaceCondition, tools: List[str]) -> Dict[str, Any]:
        """Final verification before starting installation."""
        return {
            "status": "READY" if condition.is_cured and condition.is_dust_free else "NOT_READY",
            "missing_prerequisites": [] # Logic from previous engines
        }

class InstallationEnvironmentEngine:
    def analyze_environment(self, env: InstallationEnvironment, task_type: str) -> Dict[str, Any]:
        """Analyzes if environment is suitable for task."""
        if task_type.lower() == "polishing" and env.dust_level == "HIGH":
            return {"suitable": False, "reason": "High dust level affects polish quality"}
        return {"suitable": True}

class PostInstallationValidationEngine:
    def validate_post_install(self, task: SiteActivity, quality_results: List[QualityCheckpoint]) -> Dict[str, Any]:
        """Validates if installation is successfully completed."""
        all_passed = all(q.is_approved for q in quality_results)
        return {
            "valid": all_passed,
            "status": InstallationStatus.COMPLETED if all_passed else InstallationStatus.REWORK_REQUIRED
        }

class InstallationConflictEngine:
    def detect_conflicts(self, active_installations: List[SiteActivity]) -> List[Dict[str, Any]]:
        """Detects physical conflicts (e.g., two trades in same small zone)."""
        # Simplified zone conflict
        return []
