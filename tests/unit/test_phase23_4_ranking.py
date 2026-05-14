import pytest
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator
from src.recommendation_engine.recommendation_models import ArchitecturalRecommendation, RecommendationCategory, ImpactPrediction
import uuid

@pytest.fixture
def orchestrator():
    return RecommendationOrchestrator()

def test_recommendation_ranking(orchestrator):
    session_id = "SESS_REC_4"
    
    # 1. Low priority rec
    rec_low = ArchitecturalRecommendation(
        recommendation_id=str(uuid.uuid4()), session_id=session_id, 
        category=RecommendationCategory.LAYOUT, priority="LOW", rank_score=0,
        title="Low", problem_detected="P", description="D", affected_elements=[],
        suggested_modification={}, expected_improvement="I", 
        impact=ImpactPrediction(), confidence_score=0.5
    )
    
    # 2. Critical priority rec
    rec_crit = ArchitecturalRecommendation(
        recommendation_id=str(uuid.uuid4()), session_id=session_id, 
        category=RecommendationCategory.COMPLIANCE, priority="CRITICAL", rank_score=0,
        title="Crit", problem_detected="P", description="D", affected_elements=[],
        suggested_modification={}, expected_improvement="I", 
        impact=ImpactPrediction(compliance_gain=0.9), confidence_score=0.9
    )
    
    ranked = orchestrator.ranker.rank_recommendations([rec_low, rec_crit])
    
    assert ranked[0].priority == "CRITICAL"
    assert ranked[0].rank_score > ranked[1].rank_score
