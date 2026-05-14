from typing import List, Dict, Any, Optional
from src.core.agent_registry import registry
from src.core.contracts.types import FinalResponse, VerdictResult, ParsedQuery
from src.core.query_parser.parser import QueryParser
from src.core.session.manager import SessionManager
from src.core.jurisdiction.detector import JurisdictionDetector
from src.core.jurisdiction.schema import Jurisdiction
from src.core.llm.explainer import LLMExplainer
from src.core.output_assembler.assembler import OutputAssembler

class Orchestrator:
    def __init__(self):
        self.parser = QueryParser()
        self.session_manager = SessionManager()
        self.jurisdiction_detector = JurisdictionDetector()
        self.explainer = LLMExplainer()
        self.assembler = OutputAssembler()
        self.max_turns = 5 

    def process_query(self, query: str, session_id: str = "default", include_explanation: bool = True, bypass_missing_check: bool = False) -> Any:
        parsed: ParsedQuery = self.parser.parse(query)
        session = self.session_manager.get_or_create_session(session_id)
        
        # ... (rest of the logic remains similar but we'll assemble at the end)
        
        # 3. Detect Jurisdiction
        # If explicit in query, use it. Otherwise use session. 
        # If neither, we'll pass None to RuleEngine to allow all-jurisdiction strictest resolution.
        explicit_jurisdiction = None
        query_lower = query.lower()
        if "udcpr" in query_lower: explicit_jurisdiction = Jurisdiction.UDCPR.value
        elif "local" in query_lower: explicit_jurisdiction = Jurisdiction.LOCAL.value
        elif "nbc" in query_lower: explicit_jurisdiction = Jurisdiction.NBC.value
        
        if explicit_jurisdiction:
            session.metadata["jurisdiction"] = explicit_jurisdiction
        
        jurisdiction_to_use = session.metadata.get("jurisdiction")
        
        # 4. Domain carry-over
        if not parsed.domain and session.domain:
            parsed.domain = session.domain
        
        # 5. Contextual parsing
        if session.last_asked_field and not parsed.parameters.get(session.last_asked_field):
            if parsed.parameters:
                if "generic_number" in parsed.parameters:
                    parsed.parameters[session.last_asked_field] = parsed.parameters.pop("generic_number")
                else:
                    val = next(iter(parsed.parameters.values()))
                    parsed.parameters = {session.last_asked_field: val}

        # 6. Update session state
        self.session_manager.update_session(
            session_id, 
            domain=parsed.domain, 
            params=parsed.parameters
        )
        
        if session.domain:
            agent = registry.get_agent(session.domain)
            if agent:
                required = agent.get_required_fields()
                eval_params = session.parameters.copy()
                eval_params["jurisdiction"] = jurisdiction_to_use
                
                missing = [f for f in required if f not in session.parameters]
                
                if not bypass_missing_check and missing and session.turn_count <= self.max_turns:
                    next_field = missing[0]
                    session.last_asked_field = next_field
                    question = self.session_manager.get_next_question([next_field])
                    return self.assembler.assemble(FinalResponse(
                        content=question,
                        metadata={
                            "status": "needs_info", 
                            "missing_fields": missing, 
                            "turn": session.turn_count, 
                            "jurisdiction": jurisdiction_to_use,
                            "domain": session.domain
                        }
                    ))
                
                response = agent.validate(eval_params)
                
                # Phase 7: LLM Explanation
                if include_explanation and response.verdict:
                    explanation_data = self.explainer.explain(
                        query=query,
                        clauses=response.sources[:2], # Limit to top 2
                        verdict=response.verdict
                    )
                    response.explanation = explanation_data["explanation"]
                    response.recommendation = explanation_data["recommendation"]

                self.session_manager.clear_session(session_id)
                response.metadata["jurisdiction"] = jurisdiction_to_use or "ALL (Strictest Resolved)"
                return self.assembler.assemble(response)

        if not session.domain:
            return self.assembler.assemble(FinalResponse(
                content="I'm not sure which domain this refers to. Could you clarify if it's about Architecture, Legal, or Finance?",
                metadata={"status": "ambiguous"}
            ))

        return self.assembler.assemble(FinalResponse(
            content="Something went wrong.",
            metadata={"status": "error"}
        ))

if __name__ == "__main__":
    from src.domains.architecture.agent import ArchitectureDomainAgent
    from src.domains.legal.agent import LegalDomainAgent
    from src.domains.finance.agent import FinanceDomainAgent
    
    registry.register("architecture", ArchitectureDomainAgent())
    registry.register("legal", LegalDomainAgent())
    registry.register("finance", FinanceDomainAgent())

    orchestrator = Orchestrator()

    print("--- Phase 6: Jurisdiction Engine Demo ---")
    
    # Context: NBC: 900mm, UDCPR: 1200mm.
    
    print("\nCase 1: Explicit NBC")
    q1 = "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC"
    resp1 = orchestrator.process_query(q1, "s1")
    print(f"Jurisdiction: {resp1.version}")
    print(f"Verdict: {resp1.verdict}")
    print(f"Explanation: {resp1.explanation}")

    print("\nCase 2: Explicit UDCPR")
    q2 = "Validate 1100mm corridor, 1200mm staircase, 50 occupancy for residential as per UDCPR"
    resp2 = orchestrator.process_query(q2, "s2")
    print(f"Jurisdiction: {resp2.version}")
    print(f"Verdict: {resp2.verdict}")
    print(f"Explanation: {resp2.explanation}")

    print("\nCase 3: No explicit jurisdiction (Conflicts Resolved to Strictest)")
    q3 = "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential"
    resp3 = orchestrator.process_query(q3, "s3")
    print(f"Jurisdiction: {resp3.version}")
    print(f"Verdict: {resp3.verdict}")
    print(f"Explanation: {resp3.explanation}")

