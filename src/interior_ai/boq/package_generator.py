from typing import List, Dict, Any
from ..models.boq_models import BudgetTier

class PackageGenerator:
    """
    Generates modular interior design packages.
    """
    
    def generate_room_package(self, room_type: str, tier: BudgetTier) -> Dict[str, Any]:
        packages = {
            "LIVING_ROOM": {
                BudgetTier.ECONOMY: {
                    "items": ["Basic TV Unit", "Sofa 3-Seater", "Basic Painting", "Standard Lighting"],
                    "estimated_range": "1.0L - 1.5L"
                },
                BudgetTier.MID_RANGE: {
                    "items": ["Modular TV Unit", "L-Shaped Sofa", "Texture Paint", "Peripheral False Ceiling", "LED Profile Lighting"],
                    "estimated_range": "2.5L - 4.0L"
                },
                BudgetTier.LUXURY: {
                    "items": ["Premium Veneer TV Unit", "Italian Leather Sofa", "Designer Wall Paneling", "Full Cove Ceiling", "Magnetic Track Lighting"],
                    "estimated_range": "6.0L - 10.0L"
                }
            },
            "BEDROOM": {
                BudgetTier.MID_RANGE: {
                    "items": ["Queen Size Bed", "Sliding Wardrobe", "Bedside Tables", "Basic False Ceiling"],
                    "estimated_range": "2.0L - 3.5L"
                }
            }
        }
        
        room_data = packages.get(room_type.upper(), {})
        package = room_data.get(tier, room_data.get(BudgetTier.MID_RANGE, {"error": "Package not found for this tier"}))
        
        return {
            "room_type": room_type,
            "budget_tier": tier,
            "package_details": package
        }
