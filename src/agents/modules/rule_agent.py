from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from src.core.agent_registry import registry as domain_registry

class RuleAgent(BaseAgent):
    """
    Manages rule logic and resolves applicable rules via domain agents.
    """
    def execute(self, payload: Dict[str, Any]) -> Any:
        domain = payload.get("domain")
        params = payload.get("params", {})
        
        agent = domain_registry.get_agent(domain)
        if not agent:
            return {"error": f"No rule agent found for domain: {domain}"}
            
        return agent.validate(params)
