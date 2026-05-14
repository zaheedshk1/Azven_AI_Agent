from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import DeliveryDependency

class DeliveryDependencyEngine:
    def identify_dependencies(self, items: List[Dict[str, Any]]) -> List[DeliveryDependency]:
        """
        Identifies delivery and installation dependencies between items.
        """
        dependencies = []
        
        # Logic for common dependencies
        # Flooring before Furniture
        # False ceiling before Lighting
        # Plumbing rough-in before Wall Finishes
        
        flooring_items = [i for i in items if i.get("category") == "FLOORING"]
        furniture_items = [i for i in items if i.get("category") == "FURNITURE"]
        ceiling_items = [i for i in items if i.get("category") == "CEILING"]
        lighting_items = [i for i in items if i.get("category") == "LIGHTING"]
        
        for furn in furniture_items:
            for floor in flooring_items:
                dependencies.append(DeliveryDependency(
                    item_id=furn["id"],
                    dependent_on_item_id=floor["id"],
                    dependency_type="INSTALL_AFTER"
                ))
                
        for light in lighting_items:
            for ceil in ceiling_items:
                dependencies.append(DeliveryDependency(
                    item_id=light["id"],
                    dependent_on_item_id=ceil["id"],
                    dependency_type="INSTALL_AFTER"
                ))
                
        return dependencies
