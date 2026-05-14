from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    SiteDelivery, UnloadingSlot, StagingZone, SiteInventory,
    MaterialConsumption, LogisticsRisk, SiteLogisticsTrace,
    RiskLevel, DeliveryStatus, MilestoneStatus, SiteActivity
)
import uuid
from datetime import datetime, timedelta

class DeliverySchedulingEngine:
    def schedule_delivery(self, delivery: SiteDelivery, site_ready_date: str) -> SiteDelivery:
        """Schedules delivery based on site readiness."""
        # Simple logic: ensure estimated arrival is after site ready date
        if delivery.estimated_arrival < site_ready_date:
            delivery.estimated_arrival = site_ready_date
            delivery.status = DeliveryStatus.SCHEDULED
        return delivery

class MaterialStagingEngine:
    def analyze_staging(self, material_id: str, quantity: float, zones: List[StagingZone]) -> Optional[str]:
        """Identifies the best staging zone for a material."""
        for zone in zones:
            if zone.current_load + quantity <= zone.max_capacity:
                if material_id.lower() in [m.lower() for m in zone.supported_materials]:
                    return zone.id
        return None

class InstallationReadinessEngine:
    def verify_readiness(self, task: SiteActivity, inventory: List[SiteInventory]) -> Dict[str, Any]:
        """Verifies if site and materials are ready for installation."""
        # Simplified check: check if prerequisites are done and inventory exists
        has_materials = any(inv.material_id == task.name and inv.staged_quantity > 0 for inv in inventory)
        return {
            "task_id": task.id,
            "site_ready": task.status == MilestoneStatus.PENDING and not task.prerequisites, # Simplified
            "materials_ready": has_materials,
            "overall_ready": has_materials # Simplified
        }

class StorageZoneEngine:
    def analyze_storage(self, zones: List[StagingZone]) -> Dict[str, Any]:
        """Analyzes storage capacity and risks."""
        overloaded = [z.id for z in zones if z.current_load > z.max_capacity * 0.9]
        return {
            "overloaded_zones": overloaded,
            "total_capacity": sum(z.max_capacity for z in zones),
            "current_load": sum(z.current_load for z in zones)
        }

class DeliveryDependencyEngine:
    def coordinate_dependencies(self, deliveries: List[SiteDelivery], tasks: List[SiteActivity]) -> List[Dict[str, Any]]:
        """Coordinates deliveries with task dependencies."""
        coordination = []
        for delivery in deliveries:
            # Find task that uses this material
            task = next((t for t in tasks if t.name.lower() in delivery.material_name.lower()), None)
            if task:
                is_aligned = True
                if task.start_date:
                    is_aligned = delivery.estimated_arrival <= task.start_date
                
                coordination.append({
                    "delivery_id": delivery.id,
                    "task_id": task.id,
                    "dependency_status": "ALIGNED" if is_aligned else "CONFLICT"
                })
        return coordination

class SiteAccessPlanningEngine:
    def plan_access(self, slots: List[UnloadingSlot], deliveries: List[SiteDelivery]) -> Dict[str, Any]:
        """Plans unloading slots and truck access."""
        plan = {}
        for slot in slots:
            assigned = [d.id for d in deliveries if d.unloading_slot_id == slot.id]
            plan[slot.id] = {
                "start": slot.start_time,
                "assigned_deliveries": assigned,
                "congestion_risk": "HIGH" if len(assigned) > 2 else "LOW"
            }
        return plan

class InventorySiteMappingEngine:
    def map_inventory(self, inventory: List[SiteInventory]) -> Dict[str, Any]:
        """Maps inventory to site locations."""
        return {inv.location_id: inv.on_site_quantity for inv in inventory}

class LogisticsSequencingEngine:
    def optimize_sequence(self, deliveries: List[SiteDelivery]) -> List[SiteDelivery]:
        """Optimizes delivery sequence to avoid site congestion."""
        return sorted(deliveries, key=lambda x: x.estimated_arrival)

class MaterialConsumptionForecastEngine:
    def forecast_consumption(self, material_id: str, tasks: List[SiteActivity]) -> MaterialConsumption:
        """Forecasts material consumption based on task schedule."""
        # Simple forecast based on task duration
        relevant_tasks = [t for t in tasks if t.name.lower() in material_id.lower()]
        total_days = sum(t.duration_days for t in relevant_tasks)
        return MaterialConsumption(
            material_id=material_id,
            daily_usage_forecast=10.0, # Mocked
            days_inventory_remaining=5, # Mocked
            shortage_risk=total_days > 5, # Simplified
            reorder_trigger_level=20.0
        )

class DeliveryRiskPropagationEngine:
    def propagate_risks(self, delivery: SiteDelivery, tasks: List[SiteActivity]) -> List[LogisticsRisk]:
        """Propagates delivery risks to tasks."""
        risks = []
        if delivery.status == DeliveryStatus.DELAYED:
            # Find impacted tasks
            impacted = [t.id for t in tasks if t.name.lower() in delivery.material_name.lower()]
            risks.append(LogisticsRisk(
                id=f"L-RISK-{uuid.uuid4().hex[:6]}",
                risk_type="DELIVERY_DELAY",
                impact_tasks=impacted,
                probability=1.0,
                severity=RiskLevel.HIGH
            ))
        return risks

class UnloadingCoordinationEngine:
    def coordinate_unloading(self, delivery_id: str, slots: List[UnloadingSlot]) -> Optional[str]:
        """Assigns an unloading slot to a delivery."""
        for slot in slots:
            if slot.capacity_level < 0.8:
                return slot.id
        return None

class SiteLogisticsTraceEngine:
    def generate_trace(self, action: str, material_id: Optional[str], logic: List[str]) -> SiteLogisticsTrace:
        """Generates explainable traces for logistics decisions."""
        return SiteLogisticsTrace(
            id=f"LOG_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            material_id=material_id,
            logic_chain=logic
        )
