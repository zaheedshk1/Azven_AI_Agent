from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid
import json
import os
from src.client_ai.memory.models.memory_models import (
    ClientMemoryProfile, PreferenceSnapshot, PreferenceEvolutionTrace, 
    MemoryDomain, ProjectHistory, PreferenceSignal
)
from src.client_ai.memory.engines.style_memory_engine import StyleMemoryEngine
from src.client_ai.memory.engines.material_memory_engine import MaterialMemoryEngine
from src.client_ai.memory.engines.budget_memory_engine import BudgetMemoryEngine
from src.client_ai.memory.engines.lifestyle_evolution_engine import LifestyleEvolutionEngine
from src.client_ai.memory.engines.project_history_engine import ProjectHistoryEngine
from src.client_ai.memory.engines.client_memory_reasoning_engine import ClientMemoryReasoningEngine

class ClientMemoryService:
    """Orchestrates client memory persistence and reasoning."""

    def __init__(self, storage_dir: str = "data/memory/client/"):
        self.storage_dir = storage_dir
        os.makedirs(self.storage_dir, exist_ok=True)
        
        self.style_engine = StyleMemoryEngine()
        self.material_engine = MaterialMemoryEngine()
        self.budget_engine = BudgetMemoryEngine()
        self.lifestyle_engine = LifestyleEvolutionEngine()
        self.history_engine = ProjectHistoryEngine()
        self.reasoning_engine = ClientMemoryReasoningEngine()

    def get_profile(self, client_id: str) -> ClientMemoryProfile:
        """Retrieves or creates a client memory profile."""
        file_path = os.path.join(self.storage_dir, f"{client_id}.json")
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return ClientMemoryProfile(**json.load(f))
        return ClientMemoryProfile(client_id=client_id)

    def save_profile(self, profile: ClientMemoryProfile):
        """Saves a client memory profile to disk."""
        file_path = os.path.join(self.storage_dir, f"{profile.client_id}.json")
        profile.last_updated = datetime.now()
        with open(file_path, 'w') as f:
            f.write(profile.model_dump_json(indent=2))

    def record_preference(self, client_id: str, snapshot: PreferenceSnapshot) -> PreferenceEvolutionTrace:
        """Records a new preference and updates the profile."""
        profile = self.get_profile(client_id)
        
        logic = []
        if snapshot.domain == MemoryDomain.STYLE:
            profile.style = self.style_engine.update_style_memory(profile.style, snapshot)
            logic.append(f"Updated style preference for {snapshot.key}")
        elif snapshot.domain == MemoryDomain.MATERIAL:
            profile.material = self.material_engine.update_material_memory(profile.material, snapshot)
            logic.append(f"Updated material preference for {snapshot.key}")
        elif snapshot.domain == MemoryDomain.BUDGET:
            profile.budget = self.budget_engine.update_budget_memory(profile.budget, snapshot)
            logic.append(f"Updated budget behavior for {snapshot.key}")
        elif snapshot.domain == MemoryDomain.LIFESTYLE:
            profile.lifestyle = self.lifestyle_engine.update_lifestyle_memory(profile.lifestyle, snapshot)
            logic.append(f"Updated lifestyle pattern for {snapshot.key}")

        self.save_profile(profile)
        
        return PreferenceEvolutionTrace(
            trace_id=str(uuid.uuid4()),
            client_id=client_id,
            domain=snapshot.domain,
            change_type="REINFORCEMENT" if snapshot.signal == PreferenceSignal.POSITIVE else "EVOLUTION",
            source_project=snapshot.project_id,
            logic=logic,
            confidence_score=snapshot.confidence
        )

    def add_project_to_history(self, client_id: str, record: ProjectHistory):
        profile = self.get_profile(client_id)
        profile.history = self.history_engine.add_project_record(profile.history, record)
        self.save_profile(profile)

    def get_insights(self, client_id: str) -> Dict[str, Any]:
        profile = self.get_profile(client_id)
        insights = self.reasoning_engine.reason_about_preferences(profile)
        history_summary = self.history_engine.summarize_history(profile.history)
        
        return {
            "insights": insights,
            "history_summary": history_summary,
            "lifestyle_evolutions": self.lifestyle_engine.detect_evolution([h.model_dump() for h in profile.history])
        }

# Global singleton
client_memory_service = ClientMemoryService()
