from typing import List, Dict, Any
from datetime import datetime
import uuid
from src.client_ai.models.client_models import SemanticTrace, ClientProfile
from src.client_ai.semantics.client_classifier import ClientClassifier
from src.client_ai.semantics.activity_mapping_engine import ActivityMappingEngine

class ClientSemanticService:
    """Central service for client semantic analysis and intelligence."""

    def __init__(self):
        self.classifier = ClientClassifier()
        self.activity_engine = ActivityMappingEngine()

    def analyze_client(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Performs a full semantic analysis of a client's requirements.
        """
        # 1. Map questionnaire answers to semantic signals
        signals = self._map_answers_to_signals(input_data)
        
        # 2. Classification
        profile = self.classifier.classify(signals)
        
        # 3. Activity Mapping
        routines = signals.get("routines", [])
        activities = self.activity_engine.map_activities(profile, routines)
        
        # 4. Build Trace
        trace = self._build_trace(signals, profile, activities)
        
        return {
            "profile": profile.model_dump(),
            "activities": activities,
            "trace": trace.model_dump()
        }

    def _map_answers_to_signals(self, answers: Dict[str, Any]) -> Dict[str, Any]:
        """Maps questionnaire answer IDs to semantic signals expected by the classifier."""
        signals = answers.copy() # Preserve existing signals like client_id, family if passed directly
        
        # Family Structure (from questionnaire)
        if "BASIC_1" in answers:
            count = int(answers.get("BASIC_1", 0))
            has_elderly = answers.get("BASIC_2", False)
            has_kids = answers.get("BASIC_3", False)
            
            members = []
            # Add basic adults
            adult_count = max(0, count - (1 if has_elderly else 0) - (1 if has_kids else 0))
            for i in range(adult_count):
                members.append({"id": f"a{i}", "age_group": "ADULT", "relationship": "SPOUSE" if i == 0 else "OTHER"})
            
            if has_elderly:
                members.append({"id": "e1", "age_group": "ELDERLY", "relationship": "PARENT"})
            if has_kids:
                members.append({"id": "k1", "age_group": "KID", "relationship": "CHILD"})
                
            signals["family"] = {"members": members}
        
        # Lifestyle Signals
        if answers.get("LIFESTYLE_1") == "FREQUENTLY":
            signals["social_frequency"] = "HIGH"
            
        if answers.get("WORK_1") is True:
            signals["wfh"] = True
            
        # Budget Signals
        budget_ans = answers.get("BUDGET_1", [])
        if any(m in ["Italian Marble", "Wooden Flooring"] for m in budget_ans):
            signals["budget_category"] = "HIGH"
            signals["is_luxury"] = True

        # Pass through some metadata
        signals["metadata"] = answers.get("metadata", {})
        if "STYLE_1" in answers:
            signals["metadata"]["preferred_style"] = answers.get("STYLE_1")
        if "STORAGE_1" in answers:
            signals["metadata"]["storage_demand"] = answers.get("STORAGE_1")
        
        return signals

    def _build_trace(self, input_data: Dict[str, Any], profile: ClientProfile, activities: Dict[str, Any]) -> SemanticTrace:
        logic = [
            f"Detected {profile.category} category based on family structure ({profile.family.total_count} members).",
            f"Identified {len(profile.lifestyle)} lifestyle patterns: {', '.join(profile.lifestyle)}.",
            f"Inferred {profile.privacy_preference} privacy level."
        ]
        
        if profile.family.has_elderly:
            logic.append("Elderly members detected; accessibility constraints applied.")
        if profile.family.has_kids:
            logic.append("Kids detected; safety and play zone requirements added.")

        requirements = activities.get("spatial_requirements", [])
        
        return SemanticTrace(
            id=str(uuid.uuid4()),
            source_input=input_data,
            classification_logic=logic,
            inferred_requirements=requirements,
            confidence=0.9, # Standard symbolic confidence
            timestamp=datetime.now().isoformat()
        )

# Global singleton
client_semantic_service = ClientSemanticService()
