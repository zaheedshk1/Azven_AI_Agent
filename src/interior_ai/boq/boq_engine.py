from typing import List, Dict, Any, Optional
from .pricing_engine import PricingEngine
from .material_takeoff import MaterialTakeoffEngine
from .labor_estimator import LaborEstimator
from .boq_trace import BOQTraceEngine
from ..models.boq_models import ProjectBOQ, RoomBOQ, BOQItem, BudgetTier, ExecutionType

class BOQEngine:
    """
    Core engine for generating Interior Bill of Quantities (BOQ).
    """
    
    def __init__(self):
        self.pricing = PricingEngine()
        self.takeoff = MaterialTakeoffEngine()
        self.labor = LaborEstimator({rate.execution_type: rate.rate_per_unit for rate in self.pricing.catalog.labor_rates})
        self.trace = BOQTraceEngine()

    def generate_project_boq(self, project_id: str, rooms_data: List[Dict[str, Any]], budget_tier: BudgetTier) -> ProjectBOQ:
        boq_rooms = []
        total_material = 0.0
        total_labor = 0.0
        category_totals = {}
        execution_totals = {e: 0.0 for e in ExecutionType}
        
        for room in rooms_data:
            room_id = room["room_id"]
            room_type = room["room_type"]
            area = room.get("area_sqft", 150.0)
            perimeter = room.get("perimeter_ft", 50.0)
            furniture_items = room.get("furniture", [])
            
            # Generate takeoff
            takeoff_report = self.takeoff.generate_room_takeoff(room_id, area, perimeter)
            furniture_takeoff = self.takeoff.extract_furniture_quantities(furniture_items)
            
            room_items = []
            room_subtotal = 0.0
            
            # Process room measurements
            for m in takeoff_report.measurements + furniture_takeoff:
                # Symbolic mapping of material_id to pricing
                price = self.pricing.get_material_price(m.item_id, budget_tier)
                exec_type = self._infer_execution_type(m.item_id)
                l_rate = self.pricing.get_labor_rate(exec_type)
                
                cost_data = self.pricing.calculate_item_cost(m.calculated_quantity, price, l_rate)
                
                item = BOQItem(
                    item_id=m.item_id,
                    name=m.item_id.replace("_", " ").title(),
                    category=self._infer_category(m.item_id),
                    quantity=m.calculated_quantity,
                    unit=m.unit,
                    material_cost=cost_data["material_cost"],
                    labor_cost=cost_data["labor_cost"],
                    total_cost=cost_data["total_cost"],
                    execution_type=exec_type,
                    specifications=[f"Using {m.formula_used}"],
                    reasoning_trace=[f"Price per {m.unit}: {price}", f"Labor per {m.unit}: {l_rate}"]
                )
                
                room_items.append(item)
                room_subtotal += item.total_cost
                total_material += item.material_cost
                total_labor += item.labor_cost
                
                # Update totals
                category_totals[item.category] = category_totals.get(item.category, 0.0) + item.total_cost
                execution_totals[item.execution_type] += item.total_cost
                
            boq_rooms.append(RoomBOQ(
                room_id=room_id,
                room_type=room_type,
                items=room_items,
                subtotal=room_subtotal
            ))
            
        contingency = (total_material + total_labor) * self.pricing.catalog.contingency_percentage
        
        return ProjectBOQ(
            project_id=project_id,
            rooms=boq_rooms,
            category_totals=category_totals,
            execution_totals=execution_totals,
            total_material_cost=total_material,
            total_labor_cost=total_labor,
            contingency_amount=contingency,
            grand_total=total_material + total_labor + contingency,
            budget_tier=budget_tier
        )

    def _infer_execution_type(self, item_id: str) -> ExecutionType:
        if "flooring" in item_id: return ExecutionType.CIVIL
        if "paint" in item_id: return ExecutionType.PAINTING
        if "ceiling" in item_id or "gypsum" in item_id: return ExecutionType.FALSE_CEILING
        if "wardrobe" in item_id: return ExecutionType.CARPENTRY
        return ExecutionType.MODULAR

    def _infer_category(self, item_id: str) -> str:
        if "flooring" in item_id: return "FLOORING"
        if "paint" in item_id: return "WALL_FINISH"
        if "ceiling" in item_id or "gypsum" in item_id: return "CEILING"
        if "wardrobe" in item_id: return "STORAGE"
        return "GENERAL"
