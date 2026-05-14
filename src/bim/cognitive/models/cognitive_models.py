from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class BIMSystemDependency(BaseModel):
    source_system: str
    target_system: str
    relationship_type: str
    impact_description: str
    dependency_chain: List[str] = []

class BIMFailurePropagation(BaseModel):
    root_cause: str
    propagation_chain: List[str]
    affected_systems: List[str]
    final_impact: str
    severity: str

class BIMRiskAssessment(BaseModel):
    risk_category: str
    severity: str
    affected_systems: List[str]
    root_cause: str
    recommendation: str

class BIMBuildingInsight(BaseModel):
    insight_type: str
    observation: str
    implication: str
    evidence: List[str]

class BIMSemanticConclusion(BaseModel):
    conclusion: str
    supporting_facts: List[str]
    confidence: float

class BIMOperationalConflict(BaseModel):
    conflict_type: str
    involved_systems: List[str]
    operational_impact: str
    mitigation: str

class BIMOccupancyIntelligence(BaseModel):
    occupant_density: str
    evacuation_adequacy: str
    circulation_pressure: str
    vertical_transport_status: str
    recommendations: List[str]

class BIMCognitiveTrace(BaseModel):
    reasoning_steps: List[str]
    triggered_entities: List[str]
    propagated_risks: List[str]
    final_recommendation: str

class BIMCognitiveResult(BaseModel):
    summary: str
    system_analysis: Optional[Dict[str, Any]] = None
    dependencies: List[BIMSystemDependency]
    risks: List[BIMRiskAssessment]
    failures: List[BIMFailurePropagation]
    insights: List[BIMBuildingInsight]
    occupancy: Optional[BIMOccupancyIntelligence] = None
    operations: List[BIMOperationalConflict] = []
    semantic_conclusions: List[BIMSemanticConclusion] = []
    trace: BIMCognitiveTrace

class BIMCognitiveRequest(BaseModel):
    ifc_data: Dict[str, Any]
    project_context: Optional[Dict[str, Any]] = None
    analysis_focus: Optional[List[str]] = None
