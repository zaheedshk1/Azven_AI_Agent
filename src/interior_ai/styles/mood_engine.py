from typing import List, Dict, Any

class MoodEngine:
    """
    Infers the ambiance and mood of a design.
    """
    
    def infer_mood(self, elements: List[Dict[str, Any]]) -> str:
        if not elements:
            return "Neutral Ambiance"
            
        materials = [e.get("material", "").upper() for e in elements]
        colors = [e.get("color", "").upper() for e in elements]
        lighting = [e.get("type", "").upper() for e in elements if e.get("category") == "LIGHTING"]
        
        # Symbolic mood inference
        if any("GOLD" in c or "BRASS" in m for c, m in zip(colors, materials)) or "CHANDELIER" in lighting:
            return "Grand & Luxurious"
            
        if any("WOOD" in m or "OAK" in m for m in materials) and any("WHITE" in c or "BEIGE" in c for c in colors):
            return "Warm & Cozy"
            
        if any("CONCRETE" in m or "IRON" in m for m in materials):
            return "Raw & Urban"
            
        if len(elements) < 5 and any("WHITE" in c for c in colors):
            return "Clean & Serene"
            
        return "Balanced Contemporary Ambiance"
