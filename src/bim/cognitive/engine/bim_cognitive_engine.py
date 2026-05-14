from typing import List, Dict, Any
from .bim_dependency_engine import BIMDependencyEngine
from .bim_system_reasoner import BIMSystemReasoner
from .bim_failure_propagation_engine import BIMFailurePropagationEngine
from .bim_risk_reasoning_engine import BIMRiskReasoningEngine
from .bim_occupancy_reasoner import BIMOccupancyReasoner
from .bim_operational_reasoner import BIMOperationalReasoner
from .bim_semantic_reasoner import BIMSemanticReasoner
from .bim_safety_reasoner import BIMSafetyReasoner
from .bim_building_intelligence_engine import BIMBuildingIntelligenceEngine
from ..models.cognitive_models import BIMCognitiveResult, BIMCognitiveTrace

class BIMCognitiveEngine:
    """
    Main cognitive reasoning engine for holistic BIM analysis.
    """
    def __init__(self):
        self.dependency_engine = BIMDependencyEngine()
        self.system_reasoner = BIMSystemReasoner()
        self.failure_engine = BIMFailurePropagationEngine()
        self.risk_engine = BIMRiskReasoningEngine()
        self.occupancy_reasoner = BIMOccupancyReasoner()
        self.operational_reasoner = BIMOperationalReasoner()
        self.semantic_reasoner = BIMSemanticReasoner()
        self.safety_reasoner = BIMSafetyReasoner()
        self.intelligence_engine = BIMBuildingIntelligenceEngine()

    def analyze(self, ifc_data: Dict[str, Any], context: Dict[str, Any]) -> BIMCognitiveResult:
        # 0. System Reasoning
        systems = ifc_data.get("systems", ["ARCHITECTURE", "STRUCTURE", "MEP"])
        system_analysis = self.system_reasoner.reason_systems(systems)

        # 1. Dependency Analysis
        dependencies = self.dependency_engine.analyze_dependencies(systems)

        # 2. Failure Propagation
        violations = context.get("violations", [])
        failures = self.failure_engine.analyze_propagation(violations)

        # 3. Risk Intelligence
        risks = self.risk_engine.evaluate_risks(context)
        safety_risks = self.safety_reasoner.analyze_safety(context)
        all_risks = risks + safety_risks

        # 4. Occupancy Intelligence
        occupancy_intel = self.occupancy_reasoner.analyze_occupancy(context)

        # 5. Operational Intelligence
        operations = self.operational_reasoner.evaluate_operations(context)

        # 6. Semantic Reasoning
        semantics = self.semantic_reasoner.reason_semantics(context)

        # 7. Building Insights
        insights = self.intelligence_engine.generate_insights(context)

        # 8. Cognitive Trace
        trace = self._generate_trace(dependencies, failures, all_risks)

        return BIMCognitiveResult(
            summary=f"Cognitive analysis completed for {context.get('project_name', 'Untitled Project')}.",
            system_analysis=system_analysis,
            dependencies=dependencies,
            risks=all_risks,
            failures=failures,
            insights=insights,
            occupancy=occupancy_intel,
            operations=operations,
            semantic_conclusions=semantics,
            trace=trace
        )

    def _generate_trace(self, dependencies, failures, risks) -> BIMCognitiveTrace:
        steps = [
            "Ingested BIM model and project context.",
            f"Mapped {len(dependencies)} system-level dependencies.",
            f"Identified {len(failures)} potential failure propagation chains.",
            f"Evaluated {len(risks)} building-wide risks."
        ]
        
        entities = []
        for d in dependencies: entities.append(d.source_system)
        
        propagated = []
        for f in failures: propagated.extend(f.propagation_chain)

        rec = "Implement multi-domain coordination review focused on "
        if risks:
            rec += risks[0].risk_category
        else:
            rec += "general system alignment"

        return BIMCognitiveTrace(
            reasoning_steps=steps,
            triggered_entities=list(set(entities)),
            propagated_risks=list(set(propagated)),
            final_recommendation=rec
        )
