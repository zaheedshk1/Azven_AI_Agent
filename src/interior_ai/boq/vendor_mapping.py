from typing import List, Dict
from ..models.boq_models import ExecutionType

class VendorMappingEngine:
    """
    Maps execution types to symbolic vendor categories and labor types.
    """
    
    def get_vendor_category(self, execution_type: ExecutionType) -> str:
        mapping = {
            ExecutionType.CARPENTRY: "Interior Fit-out Contractor",
            ExecutionType.CIVIL: "Civil & Masonry Contractor",
            ExecutionType.ELECTRICAL: "Electrical Services Provider",
            ExecutionType.PAINTING: "Painting Specialist",
            ExecutionType.FALSE_CEILING: "Ceiling Systems Installer",
            ExecutionType.PLUMBING: "Plumbing Services Provider",
            ExecutionType.MODULAR: "Modular Furniture Manufacturer",
            ExecutionType.DECOR: "Styling & Decor Consultant"
        }
        return mapping.get(execution_type, "General Contractor")

    def get_required_workforce(self, execution_type: ExecutionType) -> List[str]:
        workforce = {
            ExecutionType.CARPENTRY: ["Lead Carpenter", "Assistant Carpenter", "Polisher"],
            ExecutionType.CIVIL: ["Mason", "Helper", "Tile Layer"],
            ExecutionType.ELECTRICAL: ["Electrician", "Wireman"],
            ExecutionType.PAINTING: ["Painter", "Putty Specialist"]
        }
        return workforce.get(execution_type, ["General Labor"])
