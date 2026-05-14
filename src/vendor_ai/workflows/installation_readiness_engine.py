from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import InstallationReadiness

class InstallationReadinessEngine:
    def check_readiness(self, item: Dict[str, Any], site_status: Dict[str, Any]) -> InstallationReadiness:
        """
        Checks if the site is ready for a specific item installation.
        """
        item_id = item.get("id")
        category = item.get("category", "").upper()
        
        required_stage = "BASIC_STRUCTURE"
        is_ready = True
        blockers = []
        
        if category == "FURNITURE":
            required_stage = "FLOORING_COMPLETED"
            if not site_status.get("flooring_done", False):
                is_ready = False
                blockers.append("Flooring not completed")
                
        elif category == "LIGHTING":
            required_stage = "CEILING_COMPLETED"
            if not site_status.get("ceiling_done", False):
                is_ready = False
                blockers.append("False ceiling not completed")
                
        elif category == "FLOORING":
            required_stage = "CIVIL_WORK_COMPLETED"
            if not site_status.get("civil_done", False):
                is_ready = False
                blockers.append("Civil work / Screeding not completed")
                
        return InstallationReadiness(
            item_id=item_id,
            required_stage=required_stage,
            is_ready=is_ready,
            blockers=blockers
        )
