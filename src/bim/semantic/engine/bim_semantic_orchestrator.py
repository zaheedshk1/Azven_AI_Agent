from typing import List, Dict, Any
from .semantic_classifier import SemanticClassifier
from .spatial_semantic_engine import SpatialSemanticEngine
from .circulation_semantic_engine import CirculationSemanticEngine
from .structural_semantic_engine import StructuralSemanticEngine
from .zoning_semantic_engine import ZoningSemanticEngine
from .semantic_relationship_engine import SemanticRelationshipEngine
from .semantic_validation_engine import SemanticValidationEngine
from ..models.semantic_models import SemanticInterpretationResult
from src.bim.ifc.engine.bim_orchestrator import BIMOrchestrator

class BIMSemanticOrchestrator:
    """
    Coordinates full semantic building interpretation from parsed IFC data.
    """
    def __init__(self):
        self.bim_orchestrator = BIMOrchestrator()
        self.classifier = SemanticClassifier()
        self.spatial = SpatialSemanticEngine()
        self.circulation = CirculationSemanticEngine()
        self.structural = StructuralSemanticEngine()
        self.zoning = ZoningSemanticEngine()
        self.relationships = SemanticRelationshipEngine()
        self.validation = SemanticValidationEngine()

    def analyze_semantics(self, ifc_data: Dict[str, Any]) -> SemanticInterpretationResult:
        # 1. Get parsed IFC intelligence
        ifc_result = self.bim_orchestrator.process_ifc(ifc_data)
        
        # We need the raw project data to access all entities
        project = self.bim_orchestrator.parser.parse_raw(ifc_data)
        
        # 2. Classify Elements
        semantic_walls = [self.classifier.classify_wall(e) for e in project.entities if e.ifc_type == "IfcWall"]
        semantic_doors = [self.classifier.classify_door(e) for e in project.entities if e.ifc_type == "IfcDoor"]
        
        # 3. Interpret Spaces
        semantic_spaces = [self.spatial.interpret_space(e, project.relationships) for e in project.entities if e.ifc_type == "IfcSpace"]
        
        # 4. Analyze Circulation
        stairs = [e for e in project.entities if e.ifc_type == "IfcStair"]
        circulation_paths = self.circulation.identify_circulation(project.entities, stairs)
        
        # 5. Generate Zones
        zones = self.zoning.generate_zones(semantic_spaces)
        
        # 6. Build Semantic Relationships
        semantic_rels = self.relationships.generate_relationships(
            semantic_spaces, semantic_walls, semantic_doors, project.relationships
        )
        
        # 7. Validate
        warnings = self.validation.validate_semantics(semantic_spaces, semantic_rels)
        
        return SemanticInterpretationResult(
            status="SUCCESS",
            walls=semantic_walls,
            doors=semantic_doors,
            spaces=semantic_spaces,
            zones=zones,
            circulation_paths=circulation_paths,
            relationships=semantic_rels,
            warnings=warnings,
            metadata={"ifc_entities": ifc_result.entities_count}
        )
