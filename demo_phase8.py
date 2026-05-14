import json
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.agent_registry import registry
from src.domains.architecture.agent import ArchitectureDomainAgent
from src.domains.legal.agent import LegalDomainAgent
from src.domains.finance.agent import FinanceDomainAgent

# Setup
registry.register("architecture", ArchitectureDomainAgent())
registry.register("legal", LegalDomainAgent())
registry.register("finance", FinanceDomainAgent())

orchestrator = Orchestrator()

def print_result(query, response):
    print(f"\nQUERY: {query}")
    print(f"RESPONSE JSON:")
    # Convert StructuredResponse to dict for printing
    output = {
        "verdict": response.verdict,
        "explanation": response.explanation,
        "recommendation": response.recommendation,
        "citations": response.citations,
        "confidence": response.confidence,
        "version": response.version
    }
    print(json.dumps(output, indent=2))

print("--- PHASE 8: OUTPUT ASSEMBLY EXAMPLES ---")

# 1. Successful Architecture Validation (NBC)
print_result(
    "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC",
    orchestrator.process_query("Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC")
)

# 2. Failing Architecture Validation (UDCPR)
print_result(
    "Validate 1100mm corridor for residential as per UDCPR",
    orchestrator.process_query("Validate 1100mm corridor, 1200mm staircase, 50 occupancy for residential as per UDCPR")
)

# 3. Insufficient Data (Finance)
print_result(
    "Check budget for project",
    orchestrator.process_query("Check budget for project")
)

# 4. Legal Validation
print_result(
    "Validate employment contract with 15 days notice",
    orchestrator.process_query("Validate employment contract with 15 days notice")
)
