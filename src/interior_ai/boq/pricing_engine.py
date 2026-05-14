from typing import List, Dict, Any, Optional
from ..models.pricing_models import MaterialPrice, LaborRate, PricingCatalog
from ..models.boq_models import BudgetTier, ExecutionType

class PricingEngine:
    """
    Manages interior design pricing and cost calculations.
    """
    
    def __init__(self):
        self.catalog = self._initialize_default_catalog()

    def _initialize_default_catalog(self) -> PricingCatalog:
        materials = [
            # Flooring
            MaterialPrice(material_id="flooring_material", name="Standard Flooring", unit="sqft", base_price=80.0, budget_tier=BudgetTier.MID_RANGE),
            MaterialPrice(material_id="flooring_material", name="Luxury Marble", unit="sqft", base_price=450.0, budget_tier=BudgetTier.LUXURY),
            
            # Wall Finishes
            MaterialPrice(material_id="wall_paint", name="Premium Emulsion", unit="sqft", base_price=25.0, budget_tier=BudgetTier.ECONOMY),
            
            # Ceiling
            MaterialPrice(material_id="gypsum_board", name="Standard Gypsum", unit="sqft", base_price=60.0, budget_tier=BudgetTier.MID_RANGE),
            MaterialPrice(material_id="ceiling_channels", name="Ceiling Channels", unit="rft", base_price=20.0, budget_tier=BudgetTier.MID_RANGE),
            
            # Furniture (Wardrobe)
            MaterialPrice(material_id="wardrobe_carcass", name="BWR Plywood Carcass", unit="sqft", base_price=120.0, budget_tier=BudgetTier.MID_RANGE),
            MaterialPrice(material_id="wardrobe_shutters", name="Laminate Shutter", unit="sqft", base_price=80.0, budget_tier=BudgetTier.MID_RANGE),
            MaterialPrice(material_id="wardrobe_hardware", name="Standard Hardware", unit="nos", base_price=500.0, budget_tier=BudgetTier.MID_RANGE),
        ]
        
        labor_rates = [
            LaborRate(execution_type=ExecutionType.CARPENTRY, unit="sqft", rate_per_unit=120.0),
            LaborRate(execution_type=ExecutionType.CIVIL, unit="sqft", rate_per_unit=80.0),
            LaborRate(execution_type=ExecutionType.PAINTING, unit="sqft", rate_per_unit=15.0),
            LaborRate(execution_type=ExecutionType.ELECTRICAL, unit="nos", rate_per_unit=250.0),
            LaborRate(execution_type=ExecutionType.FALSE_CEILING, unit="sqft", rate_per_unit=45.0),
        ]
        
        return PricingCatalog(materials=materials, labor_rates=labor_rates)

    def get_material_price(self, material_id: str, budget_tier: BudgetTier) -> float:
        for mat in self.catalog.materials:
            if mat.material_id == material_id and mat.budget_tier == budget_tier:
                return mat.base_price
        
        # Fallback to closest match if exact tier not found
        for mat in self.catalog.materials:
            if mat.material_id == material_id:
                return mat.base_price
        
        return 0.0

    def get_labor_rate(self, execution_type: ExecutionType) -> float:
        for rate in self.catalog.labor_rates:
            if rate.execution_type == execution_type:
                return rate.rate_per_unit
        return 0.0

    def calculate_item_cost(self, quantity: float, material_price: float, labor_rate: float) -> Dict[str, float]:
        m_cost = quantity * material_price
        l_cost = quantity * labor_rate
        return {
            "material_cost": m_cost,
            "labor_cost": l_cost,
            "total_cost": m_cost + l_cost
        }
