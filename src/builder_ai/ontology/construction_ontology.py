from typing import List, Dict, Any

class ConstructionOntology:
    PHASES = {
        "SITE_PREP": ["demolition", "clearing", "layout_marking"],
        "STRUCTURAL": ["foundation", "columns", "beams", "slabs"],
        "MEP_ROUGH_IN": ["conduit_laying", "plumbing_stacks", "hvac_ducting"],
        "SURFACE_FINISH": ["plastering", "screeding", "waterproofing", "tiling"],
        "INSTALLATION": ["furniture_fixing", "lighting_fixtures", "sanitaryware"],
        "FINISHING_TOUCHES": ["painting", "polishing", "deep_cleaning"],
        "HANDOVER": ["inspection", "snag_rectification", "possession"]
    }
    
    TRADES = {
        "CIVIL": ["demolition", "screeding", "plastering", "masonry"],
        "ELECTRICAL": ["conduit_laying", "wiring", "db_fixing", "switch_installation"],
        "PLUMBING": ["plumbing_stacks", "internal_piping", "fixtures_fitting"],
        "CARPENTRY": ["modular_furniture", "veneer_work", "paneling"],
        "PAINTING": ["putty_work", "primer", "final_coat", "polishing"],
        "FLOORING": ["tile_laying", "marble_fixing", "skirting"]
    }

    DEPENDENCIES = {
        "tiling": ["screeding", "waterproofing"],
        "wiring": ["conduit_laying"],
        "switch_installation": ["wiring", "painting"],
        "furniture_fixing": ["tiling", "painting_first_coat"],
        "lighting_fixtures": ["false_ceiling_closure", "wiring"]
    }

class ConstructionOntologyEngine:
    def analyze_ontology(self) -> Dict[str, Any]:
        return {
            "phases": ConstructionOntology.PHASES,
            "trades": ConstructionOntology.TRADES,
            "core_dependencies": ConstructionOntology.DEPENDENCIES
        }

    def get_phase_activities(self, phase: str) -> List[str]:
        return ConstructionOntology.PHASES.get(phase.upper(), [])

    def get_trade_activities(self, trade: str) -> List[str]:
        return ConstructionOntology.TRADES.get(trade.upper(), [])
