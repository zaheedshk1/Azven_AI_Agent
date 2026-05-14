from typing import Dict, Optional, List
from src.core.contracts.types import SessionState

class SessionManager:
    def __init__(self):
        self.sessions: Dict[str, SessionState] = {}
        self.questions = {
            "corridor_width": "What is the corridor width in mm?",
            "staircase_width": "What is the staircase width in mm?",
            "building_type": "Is the building residential or commercial?",
            "occupancy": "What is the expected occupancy of the building?",
            "contract_type": "What is the type of contract (e.g., employment, rental)?",
            "notice_period_days": "What is the notice period in days?",
            "termination_clause_present": "Does the contract have a termination clause? (yes/no)",
            "project_budget_lakhs": "What is the total project budget in lakhs?",
            "estimated_cost_lakhs": "What is the estimated cost in lakhs?",
            "contingency_percent": "What is the contingency percentage?"
        }

    def get_or_create_session(self, session_id: str) -> SessionState:
        if session_id not in self.sessions:
            self.sessions[session_id] = SessionState(session_id=session_id)
        return self.sessions[session_id]

    def update_session(self, session_id: str, domain: Optional[str] = None, params: Dict[str, Any] = None):
        session = self.get_or_create_session(session_id)
        if domain:
            session.domain = domain
        if params:
            session.parameters.update(params)
        session.turn_count += 1

    def clear_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]

    def get_next_question(self, missing_fields: List[str]) -> Optional[str]:
        if not missing_fields:
            return None
        
        # Pick the first missing field we have a question for
        for field in missing_fields:
            if field in self.questions:
                return self.questions[field]
        
        return f"Could you provide more information about: {', '.join(missing_fields)}?"
