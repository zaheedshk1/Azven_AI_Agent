from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import CollaborationTrace
import uuid
from datetime import datetime

class VendorCommunicationEngine:
    def __init__(self):
        self.communications = []

    def notify_partner(self, session_id: str, sender: str, receiver: str, message_type: str, content: str) -> CollaborationTrace:
        """
        Simulates communication between vendors, transport partners, or contractors.
        """
        logic = [f"Partner {sender} sending {message_type} to {receiver}."]
        logic.append(f"Content: {content}")
        
        trace = CollaborationTrace(
            id=f"COMM_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            involved_partners=[sender, receiver],
            action=f"COMMUNICATION_{message_type}",
            logic_chain=logic
        )
        self.communications.append(trace)
        return trace

class ProcurementCoordinationEngine:
    def coordinate_workflow(self, session_id: str, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Coordinates complex workflows between multiple external partners.
        """
        logic = ["Analyzing multi-partner procurement coordination."]
        coordination_steps = []
        
        for item in items:
            category = item.get("category", "").upper()
            if category == "MARBLE":
                logic.append("Marble detected. Coordinating arrival before fabrication scheduling.")
                coordination_steps.append({
                    "item_id": item["id"],
                    "partner": "FABRICATOR",
                    "action": "SCHEDULE_FABRICATION",
                    "prerequisite": "DELIVERY_CONFIRMED"
                })
            elif category == "FURNITURE":
                logic.append("Furniture detected. Ensuring site painting is completed before dispatch.")
                coordination_steps.append({
                    "item_id": item["id"],
                    "partner": "INTERIOR_CONTRACTOR",
                    "action": "VERIFY_PAINTING_DONE",
                    "prerequisite": "SITE_READINESS_CHECK"
                })
                
        trace = CollaborationTrace(
            id=f"COORD_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            involved_partners=["Vendor", "Contractor", "Fabricator"],
            action="PROCUREMENT_COORDINATION",
            logic_chain=logic
        )
        
        return {
            "coordination_steps": coordination_steps,
            "coordination_trace": trace,
            "status": "SUCCESS"
        }
