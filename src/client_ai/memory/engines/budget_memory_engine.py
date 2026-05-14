from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import BudgetMemory, PreferenceSnapshot, PreferenceSignal

class BudgetMemoryEngine:
    """Tracks and updates budget behavior over time."""

    def update_budget_memory(self, current_memory: BudgetMemory, snapshot: PreferenceSnapshot) -> BudgetMemory:
        if snapshot.key == "SPENDING_RANGE":
            room = snapshot.context.get("room", "GLOBAL")
            current_val = current_memory.spending_range_preferences.get(room, 0.5)
            # value should be 0.0 to 1.0 (budget to luxury)
            target_val = float(snapshot.value)
            current_memory.spending_range_preferences[room] = (current_val + target_val * snapshot.confidence) / (1 + snapshot.confidence)
            
        elif snapshot.key == "LUXURY_UPGRADE":
            if snapshot.signal == PreferenceSignal.POSITIVE:
                current_memory.luxury_acceptance_score = min(1.0, current_memory.luxury_acceptance_score + 0.1 * snapshot.confidence)
            else:
                current_memory.luxury_acceptance_score = max(0.0, current_memory.luxury_acceptance_score - 0.1 * snapshot.confidence)
                
        elif snapshot.key == "COST_SENSITIVITY":
            target_sens = float(snapshot.value)
            current_memory.cost_sensitivity = (current_memory.cost_sensitivity + target_sens * snapshot.confidence) / (1 + snapshot.confidence)

        return current_memory
