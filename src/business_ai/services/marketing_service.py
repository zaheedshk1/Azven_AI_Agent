from typing import List, Dict, Any, Optional
from src.business_ai.semantics.marketing_engines import MarketingContentOrchestrator
from src.business_ai.models.business_models import (
    MarketingChannel, ProjectCategory, ClientTier
)

class MarketingService:
    """Service layer for AI-powered marketing campaigns."""
    def __init__(self):
        self.orchestrator = MarketingContentOrchestrator()

    def generate_campaign(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.generate_comprehensive_campaign(data)

    def generate_caption(self, tone: str, hook_type: str) -> Dict[str, Any]:
        caption = self.orchestrator.caption_engine.generate_caption(tone, hook_type)
        return caption.model_dump()

    def optimize_hashtags(self, platform: MarketingChannel, category: ProjectCategory) -> List[Dict[str, Any]]:
        hashtags = self.orchestrator.hashtag_engine.get_optimized_hashtags(platform, category)
        return [h.model_dump() for h in hashtags]

    def analyze_audience(self, tier: ClientTier) -> Dict[str, Any]:
        audience = self.orchestrator.audience_engine.analyze_audience(tier)
        return audience.model_dump()

    def adapt_content(self, post_data: Dict[str, Any], target_platform: MarketingChannel) -> Dict[str, Any]:
        from src.business_ai.models.business_models import SocialMediaPost
        post = SocialMediaPost(**post_data)
        variant = self.orchestrator.adapt_engine.adapt_content(post, target_platform)
        return variant.model_dump()

    def forecast_engagement(self, campaign_data: Dict[str, Any]) -> Dict[str, Any]:
        from src.business_ai.models.business_models import CampaignProfile
        campaign = CampaignProfile(**campaign_data)
        forecast = self.orchestrator.forecast_engine.forecast_engagement(campaign)
        return forecast.model_dump()

    def get_schedule(self, campaign_id: str) -> Dict[str, Any]:
        schedule = self.orchestrator.sched_engine.get_schedule(campaign_id)
        return schedule.model_dump()

    def analyze_campaign(self, campaign_id: str) -> Dict[str, Any]:
        analytics = self.orchestrator.analytics_engine.get_analytics(campaign_id)
        scoring = self.orchestrator.scoring_engine.score_campaign(campaign_id)
        recommendations = self.orchestrator.rec_engine.get_recommendations(campaign_id)
        
        return {
            "analytics": analytics.model_dump(),
            "performance_score": scoring.model_dump(),
            "recommendations": recommendations
        }

    def get_traces(self, campaign_id: str) -> List[Dict[str, Any]]:
        trace = self.orchestrator.trace_engine.generate_trace(
            action="FETCH_MARKETING_TRACES",
            subject_id=campaign_id,
            logic=["Retrieving historical marketing traces for campaign."],
            platforms=[MarketingChannel.INSTAGRAM, MarketingChannel.LINKEDIN]
        )
        return [trace.model_dump()]

    def get_recommendations(self, campaign_id: str) -> List[str]:
        return self.orchestrator.rec_engine.get_recommendations(campaign_id)
