from typing import List, Dict, Any
import uuid
from src.core.project.context import ProjectContext
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.contracts.types import StructuredResponse

class BatchValidator:
    """
    Executes multiple validations within a shared project context.
    """
    def __init__(self, orchestrator: Orchestrator):
        self.orchestrator = orchestrator

    def validate_project(self, context: ProjectContext, items: List[str]) -> List[StructuredResponse]:
        results = []
        # Generate a unique session ID for this batch to avoid interference
        session_id = f"batch_{uuid.uuid4().hex[:8]}"
        
        # 1. Initialize session with context
        session = self.orchestrator.session_manager.get_or_create_session(session_id)
        session.metadata.update(context.to_dict())
        
        # We also want to set domain-relevant parameters from context
        session.parameters["building_type"] = context.building_type
        session.parameters["occupancy"] = context.occupancy
        
        # 2. Process each item
        for item in items:
            # Re-ensure context is in session for each item (Orchestrator might clear/change it)
            session = self.orchestrator.session_manager.get_or_create_session(session_id)
            session.metadata.update(context.to_dict())
            session.domain = "architecture" # Batch validation usually assumes a primary domain for architecture
            session.parameters.update({
                "building_type": context.building_type,
                "occupancy": context.occupancy,
                "jurisdiction": context.jurisdiction
            })
            
            # We use the orchestrator to process each query. 
            response = self.orchestrator.process_query(item, session_id=session_id, bypass_missing_check=True)
            results.append(response)
            
        # 3. Clean up session after batch
        self.orchestrator.session_manager.clear_session(session_id)
        
        return results
