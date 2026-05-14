from typing import Any, Dict, Optional
from src.agents.registry import agent_registry
from src.core.orchestrator.orchestrator import Orchestrator
from src.agents.modules.validation_agent import ValidationAgent
from src.agents.modules.rule_agent import RuleAgent
from src.agents.modules.audit_agent import AuditAgent
from src.agents.modules.history_agent import HistoryAgent
from src.agents.mep.agent import MEPAgent
from src.agents.cost.agent import CostAgent
from config.settings import ENABLED_AGENTS

class AgentOrchestrator:
    """
    Central orchestrator that routes tasks between specialized agents.
    Optimized for production performance and maintainability.
    """
    def __init__(self):
        # Initialize core components
        self.core_orchestrator = Orchestrator()
        self._initialize_agents()

    def _initialize_agents(self):
        """Registers all enabled agents based on configuration."""
        agent_map = {
            "validation": ValidationAgent(self.core_orchestrator),
            "rule": RuleAgent(),
            "audit": AuditAgent(),
            "history": HistoryAgent(),
            "mep": MEPAgent(),
            "cost": CostAgent()
        }
        
        for agent_id in ENABLED_AGENTS:
            if agent_id in agent_map:
                agent_registry.register(agent_id, agent_map[agent_id])

    def route(self, agent_id: str, payload: Dict[str, Any]) -> Any:
        """
        Generic router that assigns tasks to specific agents.
        Includes safety checks for registered agents.
        """
        agent = agent_registry.get_agent(agent_id)
        if not agent:
            raise ValueError(f"Agent '{agent_id}' is not registered or disabled.")
        
        return agent.execute(payload)

    def validate_query(self, query: str, session_id: str = "default") -> Any:
        """Optimized entry point for validation queries."""
        return self.route("validation", {
            "query": query,
            "session_id": session_id
        })

    def audit_record(self, db_record: Dict[str, Any], log_record: Dict[str, Any]) -> Any:
        """Delegated audit task."""
        return self.route("audit", {
            "db_record": db_record,
            "log_record": log_record
        })

    def get_history(self, filters: Dict[str, Any]) -> Any:
        """Delegated history retrieval."""
        return self.route("history", {
            "action": "list",
            **filters
        })

    def get_history_by_id(self, request_id: str) -> Any:
        """Delegated single record lookup."""
        return self.route("history", {
            "action": "get_by_id",
            "request_id": request_id
        })
