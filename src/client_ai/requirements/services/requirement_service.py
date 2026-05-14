from typing import List, Dict, Any
from datetime import datetime
import uuid
from src.client_ai.requirements.models.requirement_models import ArchitecturalRequirement, DesignIntent, ConstraintWarning, RequirementTrace
from src.client_ai.requirements.engine.intent_classifier import IntentClassifier, EmotionalMapper
from src.client_ai.requirements.engine.space_inference_engine import SpaceInferenceEngine, ZoningIntelligenceEngine
from src.client_ai.requirements.engine.contradiction_detector import ContradictionDetector

class RequirementService:
    """Central service for requirement intelligence and intent conversion."""

    def __init__(self):
        self.intent_classifier = IntentClassifier()
        self.emotional_mapper = EmotionalMapper()
        self.space_engine = SpaceInferenceEngine()
        self.zoning_engine = ZoningIntelligenceEngine()
        self.conflict_detector = ContradictionDetector()

    def analyze_requirements(self, client_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full requirement analysis lifecycle.
        """
        profile = client_data.get("profile", {})
        onboarding = client_data.get("onboarding", {})
        statements = client_data.get("statements", [])

        # 1. Intent Classification
        intent = self.intent_classifier.classify_intent(profile, onboarding)
        
        # 2. Emotional Mapping
        emotional_needs = []
        for statement in statements:
            mapping = self.emotional_mapper.map_emotion(statement)
            if mapping:
                emotional_needs.append({"statement": statement, "impact": mapping})

        # 3. Space Inference
        intents_list = [intent.primary_intent] + intent.secondary_intents
        spatial_reqs = self.space_engine.infer_spaces(profile, intents_list)
        
        # 4. Zoning Inference
        privacy_pref = profile.get("privacy_preference", "MODERATE")
        zoning_reqs = self.zoning_engine.infer_zoning(intents_list, privacy_pref)
        
        all_reqs = spatial_reqs + zoning_reqs
        
        # 5. Conflict Detection
        conflicts = self.conflict_detector.detect_conflicts(all_reqs, client_data)

        # 6. Build Traces
        traces = self._build_traces(all_reqs, intent)

        return {
            "intent": intent.model_dump(),
            "emotional_mapping": emotional_needs,
            "requirements": [r.model_dump() for r in all_reqs],
            "conflicts": [c.model_dump() for c in conflicts],
            "traces": [t.model_dump() for t in traces]
        }

    def _build_traces(self, requirements: List[ArchitecturalRequirement], intent: DesignIntent) -> List[RequirementTrace]:
        traces = []
        for req in requirements:
            traces.append(RequirementTrace(
                id=str(uuid.uuid4()),
                requirement_id=req.id,
                inference_chain=[
                    f"Requirement derived from primary intent: {intent.primary_intent}",
                    f"Description: {req.description}"
                ],
                intent_mapping=intent.primary_intent,
                timestamp=datetime.now().isoformat()
            ))
        return traces

# Global singleton
requirement_service = RequirementService()
