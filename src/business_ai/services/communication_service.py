from typing import List, Dict, Any, Optional
from src.business_ai.semantics.communication_engines import CommunicationMasterOrchestrator
from src.business_ai.models.business_models import (
    LeadProfile, CommunicationIntent, CommunicationTone, CommunicationChannel,
    ProposalProfile
)

class CommunicationService:
    """Service layer for Automated Communication Intelligence."""
    def __init__(self):
        self.orchestrator = CommunicationMasterOrchestrator()

    def process_cycle(self, lead_data: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        lead = LeadProfile(**lead_data)
        return self.orchestrator.process_communication_cycle(lead, context)

    def generate_email(self, lead_data: Dict[str, Any], intent: str, tone: str) -> Dict[str, Any]:
        lead = LeadProfile(**lead_data)
        draft = self.orchestrator.email.generate_email(
            lead, CommunicationIntent(intent), CommunicationTone(tone)
        )
        return draft.model_dump()

    def draft_whatsapp(self, lead_data: Dict[str, Any], text: str, tone: str) -> Dict[str, Any]:
        lead = LeadProfile(**lead_data)
        message = self.orchestrator.whatsapp.draft_whatsapp(
            lead, text, CommunicationTone(tone)
        )
        return message.model_dump()

    def summarize_meeting(self, meeting_id: str, transcript: str) -> Dict[str, Any]:
        summary = self.orchestrator.summary.summarize_meeting(meeting_id, transcript)
        return summary.model_dump()

    def schedule_follow_up(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        lead = LeadProfile(**lead_data)
        engagement = self.orchestrator.engagement.calculate_engagement([])
        schedule = self.orchestrator.follow_up.suggest_follow_up(lead, engagement)
        return schedule.model_dump()

    def translate_message(self, text: str, target_langs: List[str]) -> Dict[str, Any]:
        translated = self.orchestrator.multi_lang.translate_message(text, target_langs)
        return translated.model_dump()

    def detect_escalation(self, sentiment: float, delay_days: int) -> Optional[Dict[str, Any]]:
        escalation = self.orchestrator.escalation.detect_escalation(sentiment, delay_days)
        return escalation.model_dump() if escalation else None

    def get_communication_traces(self, lead_id: str) -> List[Dict[str, Any]]:
        trace = self.orchestrator.trace.generate_trace(
            "FETCH_COMM_TRACES", lead_id, ["Retrieving communication history traces."], []
        )
        return [trace.model_dump()]

    def prepare_proposal_share(self, proposal_data: Dict[str, Any], channel: str) -> Dict[str, Any]:
        proposal = ProposalProfile(**proposal_data)
        return self.orchestrator.proposal.prepare_proposal_share(
            proposal, CommunicationChannel(channel)
        )
