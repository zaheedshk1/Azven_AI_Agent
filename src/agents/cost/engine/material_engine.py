from typing import List, Dict, Any
from ..models.cost_models import MaterialAnalysis

class MaterialEngine:
    """
    Deterministic material intelligence and finish compatibility.
    """
    def analyze_materials(self, materials: List[Dict[str, Any]]) -> List[MaterialAnalysis]:
        # Symbolic database of material properties
        db = {
            "MARBLE": {"class": "LUXURY", "durability": 0.7, "risks": ["STAINING", "HIGH_COST"]},
            "VITRIFIED_TILE": {"class": "STANDARD", "durability": 0.9, "risks": []},
            "ENGINEERED_STONE": {"class": "STANDARD", "durability": 0.85, "risks": []},
            "VENEER": {"class": "LUXURY", "durability": 0.6, "risks": ["SCRATCHES"]},
            "CERAMIC": {"class": "BASIC", "durability": 0.8, "risks": ["BRITTLE"]}
        }
        
        results = []
        for mat in materials:
            m_id = mat.get("id", "UNKNOWN").upper()
            props = db.get(m_id, {"class": "STANDARD", "durability": 0.75, "risks": []})
            
            results.append(MaterialAnalysis(
                material_id=m_id,
                category=mat.get("category", "Finish"),
                classification=props["class"],
                compatibility=["CONCRETE", "PLASTER"], # Symbolic
                durability_score=props["durability"],
                risks=props["risks"]
            ))
            
        return results
