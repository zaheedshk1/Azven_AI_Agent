import os
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.agent_registry import registry
from src.domains.architecture.agent import ArchitectureDomainAgent
from src.domains.legal.agent import LegalDomainAgent
from src.domains.finance.agent import FinanceDomainAgent

def test_llm_explanation():
    registry.register("architecture", ArchitectureDomainAgent())
    registry.register("legal", LegalDomainAgent())
    registry.register("finance", FinanceDomainAgent())

    orchestrator = Orchestrator()

    print("--- Phase 7: LLM Explanation Layer Demo ---")
    
    # Test Case: corridor width 850mm residential
    # Expect FAIL because NBC/UDCPR usually require more (900mm or 1200mm)
    query = "Validate 850mm corridor, 1200mm staircase, 50 occupancy for residential"
    
    print(f"\nQuery: {query}")
    response = orchestrator.process_query(query, "test_session")
    
    print(f"Status: {'ALLOWED' if response.verdict.is_allowed else 'FAILED'}")
    print(f"Reason: {response.verdict.reason}")
    print(f"Sources: {response.sources}")
    print(f"Explanation: {response.explanation}")
    print(f"Recommendation: {response.recommendation}")

if __name__ == "__main__":
    test_llm_explanation()
