from typing import List, Dict, Any
from ..models.cost_models import BOQItem, QuantityResult

class BOQEngine:
    """
    Generates symbolic BOQ structures based on quantities and material data.
    """
    def generate_boq(self, quantities: List[QuantityResult], rates: Dict[str, float]) -> List[BOQItem]:
        boq = []
        for q in quantities:
            rate = rates.get(q.category, rates.get("DEFAULT", 1000.0))
            boq.append(BOQItem(
                item_id=f"ITEM_{q.category.upper()}",
                description=f"Standard {q.category} works",
                quantity=q.value,
                unit=q.unit,
                rate=rate,
                total=q.value * rate,
                category=q.category
            ))
        return boq
