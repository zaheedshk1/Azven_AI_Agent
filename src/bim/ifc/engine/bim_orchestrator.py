from typing import List, Dict, Any
from .ifc_parser import IFCParser
from .ifc_entity_engine import IFCEntityEngine
from .ifc_relationship_engine import IFCRelationshipEngine
from .ifc_semantic_engine import IFCSemanticEngine
from .ifc_validation_engine import IFCValidationEngine
from .ifc_hierarchy_engine import IFCHierarchyEngine
from .bim_graph_builder import BIMGraphBuilder
from ..models.ifc_models import IFCParseResult

class BIMOrchestrator:
    """
    Orchestrates the conversion of raw IFC data into structured BIM intelligence.
    """
    def __init__(self):
        self.parser = IFCParser()
        self.entities = IFCEntityEngine()
        self.relationships = IFCRelationshipEngine()
        self.semantics = IFCSemanticEngine()
        self.validation = IFCValidationEngine()
        self.hierarchy = IFCHierarchyEngine()
        self.graph_builder = BIMGraphBuilder()

    def process_ifc(self, data: Dict[str, Any]) -> IFCParseResult:
        # 1. Parse raw data
        project = self.parser.parse_raw(data)
        
        # 2. Categorize and type entities
        typed_entities = self.entities.categorize_entities(project.entities)
        
        # 3. Validate integrity
        warnings = self.validation.validate_integrity(typed_entities, project.relationships)
        
        # 4. Extract semantic nodes
        semantic_nodes = self.semantics.extract_semantics(typed_entities)
        
        # 5. Build BIM Graph
        bim_graph = self.graph_builder.build_graph(semantic_nodes, project.relationships)
        
        # 6. Detect levels
        levels = list(self.hierarchy.build_hierarchy(typed_entities, project.relationships).keys())
        
        return IFCParseResult(
            status="SUCCESS" if not any("FAIL" in w for w in warnings) else "PARTIAL",
            entities_count=len(typed_entities),
            relationships_count=len(project.relationships),
            levels_detected=levels,
            graph=bim_graph,
            warnings=warnings
        )
