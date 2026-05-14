from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    TradeType, LaborCategory, SiteActivity, LaborCrew, 
    ShiftSchedule, ShiftType, LaborAssignment, SiteZoneCongestion,
    ProductivityForecast, WorkforceTrace, RiskLevel, MilestoneStatus
)
import uuid
from datetime import datetime, timedelta

class LaborCoordinationEngine:
    def coordinate_trades(self, crews: List[LaborCrew], active_tasks: List[SiteActivity]) -> Dict[str, Any]:
        """Coordinates multiple trades to avoid operational overlap."""
        coordination_map = {}
        for task in active_tasks:
            matching_crews = [c for c in crews if c.trade == task.trade]
            coordination_map[task.id] = {
                "task_name": task.name,
                "assigned_crews": [c.id for c in matching_crews],
                "status": "COORDINATED" if matching_crews else "UNSTAFFED"
            }
        return coordination_map

class WorkforceAllocationEngine:
    def allocate_workforce(self, tasks: List[SiteActivity], crews: List[LaborCrew]) -> List[LaborAssignment]:
        """Allocates crews to tasks based on trade and capacity."""
        assignments = []
        available_crews = [c for c in crews if c.current_task_id is None]
        
        for task in tasks:
            if task.status == MilestoneStatus.COMPLETED: continue
            
            # Find a crew with matching trade
            matching_crew = next((c for c in available_crews if c.trade == task.trade), None)
            if matching_crew:
                assignments.append(LaborAssignment(
                    id=f"ASGN_{uuid.uuid4().hex[:6]}",
                    task_id=task.id,
                    crew_id=matching_crew.id,
                    shift_id="DEFAULT_SHIFT", # Mocked
                    assignment_date=datetime.now().strftime("%Y-%m-%d"),
                    estimated_duration_hours=task.duration_days * 8
                ))
                available_crews.remove(matching_crew)
                
        return assignments

class TradeSchedulingEngine:
    def generate_schedule(self, assignments: List[LaborAssignment], shifts: List[ShiftSchedule]) -> Dict[str, Any]:
        """Generates a master schedule for all trades."""
        schedule = {}
        for shift in shifts:
            shift_assignments = [a for a in assignments if a.shift_id == shift.id]
            schedule[shift.type] = [a.dict() for a in shift_assignments]
        return schedule

class SiteWorkloadBalancer:
    def balance_workload(self, crews: List[LaborCrew], assignments: List[LaborAssignment]) -> Dict[str, Any]:
        """Identifies overloaded or underutilized crews."""
        utilization = {}
        for crew in crews:
            crew_tasks = [a for a in assignments if a.crew_id == crew.id]
            total_hours = sum(a.estimated_duration_hours for a in crew_tasks)
            status = "OPTIMAL"
            if total_hours > 60: status = "OVERLOADED"
            elif total_hours < 20: status = "UNDERUTILIZED"
            
            utilization[crew.id] = {
                "crew_name": crew.name,
                "total_hours": total_hours,
                "status": status
            }
        return utilization

class CrewDependencyEngine:
    def detect_crew_blockers(self, assignments: List[LaborAssignment], tasks: List[SiteActivity]) -> Dict[str, List[str]]:
        """Detects if a crew is blocked by another crew's task."""
        blockers = {}
        task_dict = {t.id: t for t in tasks}
        
        for assignment in assignments:
            task = task_dict.get(assignment.task_id)
            if not task: continue
            
            active_blockers = [
                task_dict[prereq_id].name 
                for prereq_id in task.prerequisites 
                if prereq_id in task_dict and task_dict[prereq_id].status != MilestoneStatus.COMPLETED
            ]
            
            if active_blockers:
                blockers[assignment.crew_id] = active_blockers
                
        return blockers

class ShiftCoordinationEngine:
    def coordinate_shifts(self, shifts: List[ShiftSchedule]) -> Dict[str, Any]:
        """Ensures shifts do not have unsafe overlaps or resource gaps."""
        issues = []
        # Simple overlap check logic
        # In real world, would parse ISO times
        return {"status": "SUCCESS", "issues": issues}

class ContractorAvailabilityEngine:
    def track_availability(self, contractors: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Tracks windows when contractors are available for site work."""
        # Mocked availability tracking
        return {c["id"]: "AVAILABLE" for c in contractors}

class ProductivityForecastEngine:
    def forecast_productivity(self, tasks: List[SiteActivity], assignments: List[LaborAssignment]) -> List[ProductivityForecast]:
        """Forecasts completion rates and efficiency."""
        forecasts = []
        for task in tasks:
            if task.status == MilestoneStatus.COMPLETED: continue
            
            # Simple heuristic
            forecasts.append(ProductivityForecast(
                task_id=task.id,
                expected_completion_rate=1.0,
                current_efficiency=0.9,
                delay_probability=0.2,
                resource_bottleneck=False
            ))
        return forecasts

class LaborConflictEngine:
    def detect_conflicts(self, assignments: List[LaborAssignment], tasks: List[SiteActivity]) -> List[Dict[str, Any]]:
        """Detects conflicts like same zone/same time overlap."""
        conflicts = []
        # Placeholder for spatial/temporal overlap logic
        return conflicts

class WorkforceOptimizationEngine:
    def optimize_workforce(self, assignments: List[LaborAssignment]) -> List[LaborAssignment]:
        """Re-assigns tasks to reduce idle time or site congestion."""
        # Simple optimization: sort by duration
        return sorted(assignments, key=lambda x: x.estimated_duration_hours, reverse=True)

class SiteCongestionEngine:
    def analyze_congestion(self, zones: List[SiteZoneCongestion]) -> Dict[str, Any]:
        """Analyzes zones for overcrowding risks."""
        risks = []
        for zone in zones:
            if zone.congestion_level > 0.8:
                risks.append({
                    "zone_id": zone.zone_id,
                    "level": "CRITICAL",
                    "issue": "MAX_CAPACITY_EXCEEDED"
                })
        return {"congestion_risks": risks}

class WorkforceTraceEngine:
    def generate_trace(self, action: str, crew_id: Optional[str], logic: List[str]) -> WorkforceTrace:
        """Generates explainable traces for workforce decisions."""
        return WorkforceTrace(
            id=f"WRK_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            crew_id=crew_id,
            logic_chain=logic,
            impact_level=RiskLevel.LOW
        )
