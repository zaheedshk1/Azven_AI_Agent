from typing import List, Dict, Any
from src.vendor_ai.workflows.workflow_trace_engine import WorkflowTraceEngine

class VendorCoordinationEngine:
    def __init__(self):
        self.trace_engine = WorkflowTraceEngine()

    def coordinate_vendors(self, vendors: List[Dict[str, Any]], delivery_schedule: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Coordinates multiple vendors and detects logistics conflicts.
        """
        logic = ["Initiating multi-vendor coordination."]
        conflicts = []
        
        # Simple conflict detection: multiple deliveries on the same day to the same site
        dates = {}
        for delivery in delivery_schedule:
            date = delivery.get("date")
            if date not in dates:
                dates[date] = []
            dates[date].append(delivery)
            
        for date, deliveries in dates.items():
            if len(deliveries) > 1:
                conflicts.append({
                    "date": date,
                    "conflict": "SIMULTANEOUS_DELIVERY",
                    "vendors": [d.get("vendor_id") for d in deliveries],
                    "severity": "MEDIUM"
                })
                logic.append(f"Detected simultaneous delivery conflict on {date} for {len(deliveries)} vendors.")
                
        logic.append(f"Coordinated {len(vendors)} vendors across {len(delivery_schedule)} delivery points.")
        
        trace = self.trace_engine.generate_trace(
            "VENDOR_COORDINATION",
            logic,
            risks=[c["conflict"] for c in conflicts]
        )
        
        return {
            "conflicts": conflicts,
            "coordination_trace": trace,
            "status": "SUCCESS" if not conflicts else "WARNING"
        }
