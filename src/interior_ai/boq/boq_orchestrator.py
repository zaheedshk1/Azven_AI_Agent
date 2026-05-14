from typing import List, Dict, Any
from .furniture_quantity_engine import FurnitureQuantityEngine
from .material_quantity_engine import MaterialQuantityEngine
from .ceiling_quantity_engine import CeilingQuantityEngine
from .paint_estimation_engine import PaintEstimationEngine
from .lighting_quantity_engine import LightingQuantityEngine
from .flooring_quantity_engine import FlooringQuantityEngine
from .wall_finish_engine import WallFinishEngine
from .wastage_engine import WastageEngine
from .cost_hook_engine import CostHookEngine
from .boq_trace_engine import BOQTraceEngine
from ..models.boq_models import ProjectBOQ, RoomBOQ, BOQItem, BudgetTier, ExecutionType

class BOQOrchestrator:
    """
    Unified orchestration pipeline for Interior BOQ Intelligence.
    """
    
    def __init__(self):
        self.furniture_engine = FurnitureQuantityEngine()
        self.material_engine = MaterialQuantityEngine()
        self.ceiling_engine = CeilingQuantityEngine()
        self.paint_engine = PaintEstimationEngine()
        self.lighting_engine = LightingQuantityEngine()
        self.flooring_engine = FlooringQuantityEngine()
        self.wall_finish_engine = WallFinishEngine()
        self.wastage_engine = WastageEngine()
        self.cost_hook = CostHookEngine()
        self.trace_engine = BOQTraceEngine()

    def generate_full_boq(self, project_id: str, rooms_data: List[Dict[str, Any]], tier: BudgetTier) -> ProjectBOQ:
        boq_rooms = []
        category_totals = {}
        execution_totals = {e: 0.0 for e in ExecutionType}
        total_material = 0.0
        total_labor = 0.0
        
        multipliers = self.cost_hook.get_tier_multipliers()
        multiplier = multipliers.get(tier, 1.0)
        
        # Aggregate raw areas for material takeoff
        total_ply_area = 0.0
        total_lam_area = 0.0
        total_edge_rft = 0.0
        
        for room in rooms_data:
            room_id = room.get("id", "UNKNOWN")
            room_type = room.get("room_type", "GENERAL")
            area = room.get("area_sqft", 150.0)
            perimeter = room.get("perimeter_ft", 50.0)
            furniture = room.get("furniture", [])
            
            room_items = []
            
            # 1. Flooring
            floor_q = self.flooring_engine.estimate_flooring_boq(area, perimeter)
            room_items.extend(self._convert_to_boq_items(floor_q, ExecutionType.CIVIL, multiplier))
            
            # 2. Ceiling
            ceiling_q = self.ceiling_engine.estimate_ceiling_boq(area, perimeter)
            room_items.extend(self._convert_to_boq_items(ceiling_q, ExecutionType.FALSE_CEILING, multiplier))
            
            # 3. Paint
            paint_q = self.paint_engine.estimate_paint_boq(area + (perimeter * 10)) # Area + walls
            room_items.extend(self._convert_to_boq_items(paint_q, ExecutionType.PAINTING, multiplier))
            
            # 4. Furniture
            for f in furniture:
                f_q = self.furniture_engine.estimate_item_quantities(f.get("type"), f.get("dimensions", {}))
                room_items.extend(self._convert_to_boq_items(f_q, ExecutionType.CARPENTRY, multiplier))
                
                # Extract raw areas for takeoff
                for mq in f_q:
                    if "plywood" in mq.item_id: total_ply_area += mq.raw_value
                    if "laminate" in mq.item_id: total_lam_area += mq.raw_value
                    if "edge_banding" in mq.item_id: total_edge_rft += mq.raw_value
            
            # 5. Lighting
            light_q = self.lighting_engine.estimate_lighting_boq(area, perimeter)
            room_items.extend(self._convert_to_boq_items(light_q, ExecutionType.ELECTRICAL, multiplier))
            
            # 6. Specialized Wall Finish
            wall_finish = room.get("wall_finish", "Painting")
            if wall_finish != "Painting":
                wf_q = self.wall_finish_engine.estimate_wall_finish(perimeter, 10.0, wall_finish)
                room_items.extend(self._convert_to_boq_items(wf_q, ExecutionType.CIVIL, multiplier))
            
            subtotal = sum(item.total_cost for item in room_items)
            boq_rooms.append(RoomBOQ(
                room_id=room_id,
                room_type=room_type,
                items=room_items,
                subtotal=subtotal
            ))
            
            for item in room_items:
                category_totals[item.category] = category_totals.get(item.category, 0.0) + item.total_cost
                execution_totals[item.execution_type] += item.total_cost
                total_material += item.material_cost
                total_labor += item.labor_cost
                
        contingency = (total_material + total_labor) * 0.05
        
        # Add material summary to traces
        takeoff_trace = self.trace_engine.create_trace(
            "MATERIAL_TAKEOFF",
            [
                f"Total Plywood Area: {total_ply_area:.2f} sqft",
                f"Total Laminate Area: {total_lam_area:.2f} sqft",
                f"Total Edge Banding: {total_edge_rft:.2f} rft",
                f"Plywood Sheets: {self.material_engine.calculate_plywood_sheets(total_ply_area).calculated_quantity} nos",
                f"Laminate Sheets: {self.material_engine.calculate_laminate_sheets(total_lam_area).calculated_quantity} nos"
            ]
        )
        
        tier_trace = self.trace_engine.create_trace(
            "COST_TIER_ANALYSIS",
            [
                f"Selected Budget Tier: {tier.value}",
                f"Base Rate Multiplier: {multiplier}",
                f"Total Material Cost: {total_material:.2f}",
                f"Total Labor Cost: {total_labor:.2f}"
            ]
        )
        
        return ProjectBOQ(
            project_id=project_id,
            rooms=boq_rooms,
            category_totals=category_totals,
            execution_totals=execution_totals,
            total_material_cost=total_material,
            total_labor_cost=total_labor,
            contingency_amount=contingency,
            grand_total=total_material + total_labor + contingency,
            budget_tier=tier,
            traces=[takeoff_trace, tier_trace]
        )

    def _convert_to_boq_items(self, measurements: List[Any], exec_type: ExecutionType, multiplier: float) -> List[BOQItem]:
        items = []
        for m in measurements:
            base_rate = self.cost_hook.get_symbolic_base_rate(m.item_id)
            final_rate = base_rate * multiplier
            
            # Symbolic split: 70% material, 30% labor
            m_cost = m.calculated_quantity * final_rate * 0.7
            l_cost = m.calculated_quantity * final_rate * 0.3
            
            items.append(BOQItem(
                item_id=m.item_id,
                name=m.item_id.replace("_", " ").title(),
                category=self._infer_category(m.item_id),
                quantity=m.calculated_quantity,
                unit=m.unit,
                material_cost=m_cost,
                labor_cost=l_cost,
                total_cost=m_cost + l_cost,
                execution_type=exec_type,
                specifications=[f"Formula: {m.formula_used}"],
                reasoning_trace=[f"Base rate: {base_rate}", f"Tier multiplier: {multiplier}"]
            ))
        return items

    def _infer_category(self, item_id: str) -> str:
        if "floor" in item_id: return "FLOORING"
        if "paint" in item_id or "primer" in item_id or "putty" in item_id: return "WALL_FINISH"
        if "ceiling" in item_id or "gypsum" in item_id or "cove" in item_id: return "CEILING"
        if "wardrobe" in item_id or "bed" in item_id or "tv_unit" in item_id: return "FURNITURE"
        if "spotlight" in item_id or "strip" in item_id or "driver" in item_id: return "LIGHTING"
        return "GENERAL"
