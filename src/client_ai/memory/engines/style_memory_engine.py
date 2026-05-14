from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import StyleMemory, PreferenceSnapshot, PreferenceSignal

class StyleMemoryEngine:
    """Tracks and updates style preferences over time."""

    def update_style_memory(self, current_memory: StyleMemory, snapshot: PreferenceSnapshot) -> StyleMemory:
        """Updates style memory based on a new preference snapshot."""
        style_name = snapshot.key
        
        if snapshot.signal == PreferenceSignal.POSITIVE:
            # Increase score for preferred style
            current_score = current_memory.preferred_styles.get(style_name, 0.0)
            # Simple reinforcement: move 10% closer to 1.0 based on confidence
            relevance = snapshot.confidence * 0.1
            current_memory.preferred_styles[style_name] = min(1.0, current_score + (1.0 - current_score) * relevance)
            
            # If it was in rejected, remove it
            if style_name in current_memory.rejected_styles:
                current_memory.rejected_styles.remove(style_name)
        
        elif snapshot.signal == PreferenceSignal.NEGATIVE:
            # Mark as rejected and reduce score if exists
            if style_name not in current_memory.rejected_styles:
                current_memory.rejected_styles.append(style_name)
            
            if style_name in current_memory.preferred_styles:
                current_score = current_memory.preferred_styles[style_name]
                current_memory.preferred_styles[style_name] = max(0.0, current_score - 0.2 * snapshot.confidence)

        # Infer luxury and minimal/maximal bias from context if available
        if "luxury_score" in snapshot.context:
            ls = snapshot.context["luxury_score"]
            current_memory.luxury_inclination = (current_memory.luxury_inclination + ls) / 2
            
        if "minimalism_score" in snapshot.context:
            ms = snapshot.context["minimalism_score"]
            current_memory.minimal_maximal_bias = (current_memory.minimal_maximal_bias + ms) / 2

        return current_memory

    def detect_patterns(self, memory: StyleMemory) -> List[str]:
        """Detects high-level style patterns."""
        patterns = []
        top_styles = sorted(memory.preferred_styles.items(), key=lambda x: x[1], reverse=True)
        
        if top_styles and top_styles[0][1] > 0.7:
            patterns.append(f"Strong affinity for {top_styles[0][0]}")
            
        if memory.luxury_inclination > 0.8:
            patterns.append("High luxury inclination detected")
        elif memory.luxury_inclination < 0.3:
            patterns.append("Value-oriented / Budget-focused style detected")
            
        if memory.minimal_maximal_bias < 0.3:
            patterns.append("Strong minimalist preference")
        elif memory.minimal_maximal_bias > 0.7:
            patterns.append("Maximalist / Ornamentation preference")
            
        return patterns
