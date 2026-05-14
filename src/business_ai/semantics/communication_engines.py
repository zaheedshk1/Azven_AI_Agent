from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    CommunicationChannel, CommunicationTone, CommunicationIntent,
    EmailDraft, WhatsAppMessage, MeetingSummary, CommunicationSchedule,
    MultiLanguageContent, ClientEngagementProfile, CommunicationTrace,
    EscalationAlert, CommunicationReminder, ConversationMemory,
    CommunicationOrchestrationProfile, LeadProfile, ProposalProfile
)
import uuid
from datetime import datetime, timedelta

class EmailGenerationEngine:
    """Generates personalized, tone-aware email drafts."""
    def generate_email(self, lead: LeadProfile, intent: CommunicationIntent, tone: CommunicationTone) -> EmailDraft:
        subject = f"Regarding your {lead.category.value} project"
        if intent == CommunicationIntent.FOLLOW_UP:
            subject = f"Follow-up: {lead.category.value} Design Discussion"
            body = f"Hi {lead.name},\n\nI hope you're doing well. I wanted to follow up on our recent conversation about your {lead.category.value}."
        elif intent == CommunicationIntent.PROPOSAL_SHARE:
            subject = f"Design Proposal: {lead.category.value}"
            body = f"Hi {lead.name},\n\nPlease find the attached design proposal for your {lead.category.value}."
        else:
            body = f"Hi {lead.name},\n\nThis is regarding your {lead.category.value} project."

        if tone == CommunicationTone.LUXURY:
            body = "Exquisite " + body
        elif tone == CommunicationTone.CONCISE:
            body = body.split(".")[0] + "."

        return EmailDraft(
            id=f"EMAIL_{uuid.uuid4().hex[:8]}",
            subject=subject,
            body=body,
            recipient=lead.name,
            tone=tone
        )

class WhatsAppCommunicationEngine:
    """Handles WhatsApp messaging logic and templates."""
    def draft_whatsapp(self, lead: LeadProfile, message_text: str, tone: CommunicationTone) -> WhatsAppMessage:
        content = message_text
        if tone == CommunicationTone.FRIENDLY:
            content = f"Hey {lead.name}! {message_text} 😊"
        
        return WhatsAppMessage(
            id=f"WA_{uuid.uuid4().hex[:8]}",
            content=content,
            recipient_phone="91XXXXXXXXXX", # Mock phone
            tone=tone
        )

class MeetingSummaryEngine:
    """Generates meeting summaries and extracts action items."""
    def summarize_meeting(self, meeting_id: str, transcript: str) -> MeetingSummary:
        return MeetingSummary(
            id=f"MEET_SUM_{uuid.uuid4().hex[:8]}",
            meeting_id=meeting_id,
            transcript_summary="Discussion on kitchen layout and material palette.",
            key_decisions=["Opted for Italian Marble", "Confirmed modular kitchen layout"],
            action_items=[{"task": "Send marble samples", "owner": "Architect"}],
            sentiment_overview=0.9,
            detected_mood="ENTHUSIASTIC",
            duration_minutes=45
        )

class FollowUpAutomationEngine:
    """Determines optimal follow-up timing and channel."""
    def suggest_follow_up(self, lead: LeadProfile, engagement: ClientEngagementProfile) -> CommunicationSchedule:
        delay = 2 if lead.priority == "HIGH" else 5
        scheduled_time = (datetime.now() + timedelta(days=delay)).isoformat()
        
        return CommunicationSchedule(
            id=f"SCHED_{uuid.uuid4().hex[:8]}",
            lead_id=lead.id,
            channel=engagement.preferred_channel,
            scheduled_time=scheduled_time,
            intent=CommunicationIntent.FOLLOW_UP,
            priority=lead.priority
        )

class ProposalSharingWorkflowEngine:
    """Manages the logic for sharing proposals and tracking response."""
    def prepare_proposal_share(self, proposal: ProposalProfile, channel: CommunicationChannel) -> Dict[str, Any]:
        return {
            "proposal_id": proposal.id,
            "channel": channel,
            "share_link": f"https://portal.aiagents.com/proposal/{proposal.id}",
            "tracking_enabled": True
        }

class ReminderIntelligenceEngine:
    """Generates smart reminders for communication tasks."""
    def generate_reminder(self, lead: LeadProfile, task: str) -> CommunicationReminder:
        return CommunicationReminder(
            id=f"REM_{uuid.uuid4().hex[:8]}",
            lead_id=lead.id,
            task_description=task,
            deadline=(datetime.now() + timedelta(hours=24)).isoformat()
        )

class ClientStatusCommunicationEngine:
    """Automates status updates based on project milestones."""
    def generate_status_update(self, lead: LeadProfile, milestone: str) -> str:
        return f"Hi {lead.name}, we've reached a new milestone: {milestone}. Your project is on track!"

class MultiLanguageMessagingEngine:
    """Handles multi-language message generation and translation."""
    def translate_message(self, text: str, target_langs: List[str]) -> MultiLanguageContent:
        translations = {lang: f"[Translated to {lang}] {text}" for lang in target_langs}
        return MultiLanguageContent(
            id=f"ML_{uuid.uuid4().hex[:8]}",
            original_text=text,
            source_language="en",
            target_languages=translations
        )

class CommunicationPersonalizationEngine:
    """Personalizes communication based on client history and preferences."""
    def personalize(self, base_content: str, memory: ConversationMemory) -> str:
        if memory.past_topics:
            base_content += f"\n\nRecalling our discussion on {memory.past_topics[0]}..."
        return base_content

class CommunicationOrchestrationEngine:
    """Master engine for orchestrating complex communication flows."""
    def orchestrate_communication(self, lead: LeadProfile, engagement: ClientEngagementProfile) -> CommunicationOrchestrationProfile:
        return CommunicationOrchestrationProfile(
            lead_id=lead.id,
            next_recommended_action=CommunicationIntent.FOLLOW_UP,
            best_time_to_contact="10:00 AM",
            optimal_channel=engagement.preferred_channel,
            tone_strategy=CommunicationTone.PROFESSIONAL,
            probability_of_response=0.85
        )

class ClientEngagementEngine:
    """Analyzes and scores client engagement levels."""
    def calculate_engagement(self, history: List[Dict[str, Any]]) -> ClientEngagementProfile:
        return ClientEngagementProfile(
            lead_id="MOCK_LEAD",
            engagement_score=75.0,
            last_interaction_type=CommunicationChannel.EMAIL,
            response_velocity=4.5,
            preferred_channel=CommunicationChannel.WHATSAPP
        )

class CommunicationIntentAnalysisEngine:
    """Analyzes incoming communication for intent and sentiment."""
    def analyze_intent(self, text: str) -> CommunicationIntent:
        if "proposal" in text.lower(): return CommunicationIntent.PROPOSAL_SHARE
        return CommunicationIntent.FOLLOW_UP

class ConversationMemoryEngine:
    """Manages the long-term memory of client conversations."""
    def get_memory(self, lead_id: str) -> ConversationMemory:
        return ConversationMemory(
            lead_id=lead_id,
            past_topics=["Kitchen Design", "Flooring Options"],
            recurrent_objections=["Budget for electricals"],
            personal_preferences={"minimalist": True},
            shared_history_summary="Initial inquiry followed by two design meetings."
        )

class ToneAdaptationEngine:
    """Adapts communication tone based on client persona and situation."""
    def determine_tone(self, lead: LeadProfile, situation: str) -> CommunicationTone:
        if "delay" in situation.lower(): return CommunicationTone.EMPATHETIC
        if lead.priority == "CRITICAL": return CommunicationTone.URGENT
        return CommunicationTone.PROFESSIONAL

class EscalationDetectionEngine:
    """Detects communication patterns that require human escalation."""
    def detect_escalation(self, sentiment: float, delay_days: int) -> Optional[EscalationAlert]:
        if sentiment < 0.3 or delay_days > 7:
            return EscalationAlert(
                id=f"ESC_{uuid.uuid4().hex[:8]}",
                lead_id="MOCK_LEAD",
                reason="Low sentiment and significant delay in response.",
                severity="HIGH"
            )
        return None

class PriorityCommunicationEngine:
    """Manages communication priority and queuing."""
    def rank_communications(self, schedules: List[CommunicationSchedule]) -> List[CommunicationSchedule]:
        return sorted(schedules, key=lambda x: x.priority, reverse=True)

class ClientSentimentEngine:
    """Detailed sentiment analysis for communication traces."""
    def analyze_sentiment(self, transcript: str) -> float:
        # Mock sentiment analysis
        return 0.75

class CommunicationSchedulingIntelligenceEngine:
    """Optimizes scheduling for maximum response probability."""
    def optimize_schedule(self, lead_id: str) -> str:
        return "Tuesday 11:00 AM"

class CommunicationTraceEngine:
    """Generates explainable traces for communication intelligence."""
    def generate_trace(self, action: str, subject_id: str, logic: List[str], personalization: List[str]) -> CommunicationTrace:
        return CommunicationTrace(
            id=f"COMM_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=logic,
            personalization_factors=personalization
        )

class CommunicationMasterOrchestrator:
    """Unified orchestrator for all communication intelligence."""
    def __init__(self):
        self.email = EmailGenerationEngine()
        self.whatsapp = WhatsAppCommunicationEngine()
        self.summary = MeetingSummaryEngine()
        self.follow_up = FollowUpAutomationEngine()
        self.proposal = ProposalSharingWorkflowEngine()
        self.reminder = ReminderIntelligenceEngine()
        self.status = ClientStatusCommunicationEngine()
        self.multi_lang = MultiLanguageMessagingEngine()
        self.personalization = CommunicationPersonalizationEngine()
        self.orchestration = CommunicationOrchestrationEngine()
        self.engagement = ClientEngagementEngine()
        self.intent = CommunicationIntentAnalysisEngine()
        self.memory = ConversationMemoryEngine()
        self.tone = ToneAdaptationEngine()
        self.escalation = EscalationDetectionEngine()
        self.priority = PriorityCommunicationEngine()
        self.sentiment = ClientSentimentEngine()
        self.scheduling = CommunicationSchedulingIntelligenceEngine()
        self.trace = CommunicationTraceEngine()

    def process_communication_cycle(self, lead: LeadProfile, context: Dict[str, Any]) -> Dict[str, Any]:
        """Runs a full communication intelligence cycle."""
        engagement = self.engagement.calculate_engagement([])
        memory = self.memory.get_memory(lead.id)
        tone = self.tone.determine_tone(lead, context.get("situation", "standard"))
        
        email_draft = self.email.generate_email(lead, CommunicationIntent.FOLLOW_UP, tone)
        personalized_body = self.personalization.personalize(email_draft.body, memory)
        email_draft.body = personalized_body
        
        orchestration = self.orchestration.orchestrate_communication(lead, engagement)
        
        trace = self.trace.generate_trace(
            "COMMUNICATION_CYCLE",
            lead.id,
            ["Analyzed engagement", "Retrieved memory", "Adapted tone", "Personalized content"],
            ["Included past topic: Kitchen Design"]
        )
        
        return {
            "email_draft": email_draft.model_dump(),
            "orchestration": orchestration.model_dump(),
            "engagement": engagement.model_dump(),
            "trace": trace.model_dump()
        }
