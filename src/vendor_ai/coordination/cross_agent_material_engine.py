from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import CrossAgentMaterialState

class CrossAgentMaterialEngine:
    def __init__(self):
        self.material_states: Dict[str, CrossAgentMaterialState] = {}

    def update_material_approval(self, material_id: str, agent: str, approved: bool) -> CrossAgentMaterialState:
        """
        Updates approval status from a specific agent for a material.
        """
        if material_id not in self.material_states:
            self.material_states[material_id] = CrossAgentMaterialState(material_id=material_id)
        
        state = self.material_states[material_id]
        
        if agent.upper() == "ARCHITECTURAL":
            state.architectural_approval = approved
        elif agent.upper() == "INTERIOR":
            state.interior_approval = approved
        elif agent.upper() == "COMPLIANCE":
            state.compliance_approval = approved
            
        # Determine status
        if state.architectural_approval and state.interior_approval and state.compliance_approval:
            state.current_status = "APPROVED"
        elif not any([state.architectural_approval, state.interior_approval, state.compliance_approval]):
            state.current_status = "PENDING"
        else:
            state.current_status = "IN_REVIEW"
            
        return state

    def get_material_readiness(self, material_id: str) -> bool:
        state = self.material_states.get(material_id)
        return state.current_status == "APPROVED" if state else False
