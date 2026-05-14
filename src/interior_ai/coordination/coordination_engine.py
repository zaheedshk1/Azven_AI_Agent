from typing import List, Dict, Any, Optional
from src.interior_ai.coordination.agent_registry import interior_agent_registry
from src.interior_ai.coordination.coordination_session import CoordinationSessionManager
from src.interior_ai.coordination.priority_engine import PriorityEngine
from src.interior_ai.coordination.shared_reasoning_engine import SharedReasoningEngine
from src.interior_ai.coordination.conflict_resolution_engine import ConflictResolutionEngine
from src.interior_ai.coordination.design_consensus_engine import DesignConsensusEngine
from src.interior_ai.coordination.recommendation_merger import RecommendationMerger
from src.interior_ai.coordination.trace_aggregator import TraceAggregator
from src.interior_ai.coordination.coordination_models import ReasoningTrace, AgentRecommendation

class CoordinationEngine:
    """
    Central engine for managing the lifecycle of multi-agent coordination.
    Handles the sequence, state, and timeline of agent collaboration.
    """
    def __init__(self):
        self.session_manager = CoordinationSessionManager()
        self.priority_engine = PriorityEngine()
        self.reasoning_engine = SharedReasoningEngine()
        self.conflict_engine = ConflictResolutionEngine()
        self.consensus_engine = DesignConsensusEngine()
        self.recommendation_merger = RecommendationMerger()
        self.trace_aggregator = TraceAggregator()

    def coordinate(self, session_id: str, design_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs a complete coordination workflow across multiple domain agents.
        """
        # 1. Session Setup
        session = self.session_manager.get_session(session_id) or self.session_manager.create_session(session_id)
        self.session_manager.log_event(session_id, {
            "type": "COORDINATION_START", 
            "agent": "System", 
            "activity": "Multi-agent coordination cycle initiated"
        })

        # 2. Sequential Agent Execution (Priority-ordered)
        agent_ids = interior_agent_registry.get_priority_order()
        agent_outputs = {}

        for agent_id in agent_ids:
            self.session_manager.log_event(session_id, {
                "type": "AGENT_EXECUTION", 
                "agent": agent_id, 
                "activity": f"Executing {agent_id} domain analysis"
            })
            
            output = self._execute_agent(agent_id, design_data)
            agent_outputs[agent_id] = output
            
            # Register reasoning traces
            for trace_data in output.get("traces", []):
                self.reasoning_engine.add_trace(agent_id, ReasoningTrace(**trace_data))

        # 3. Conflict Identification
        self.session_manager.log_event(session_id, {
            "type": "CONFLICT_ANALYSIS", 
            "agent": "System", 
            "activity": "Detecting cross-agent design conflicts"
        })
        conflicts = self.conflict_engine.detect_conflicts(agent_outputs)
        for conflict in conflicts:
            session.conflict_history.append(conflict.model_dump())

        # 4. Consensus Generation
        self.session_manager.log_event(session_id, {
            "type": "CONSENSUS_BUILDING", 
            "agent": "System", 
            "activity": "Synthesizing design consensus"
        })
        consensus = self.consensus_engine.calculate_consensus(agent_outputs)

        # 5. Recommendation Synthesis
        self.session_manager.log_event(session_id, {
            "type": "RECOMMENDATION_SYNTHESIS", 
            "agent": "System", 
            "activity": "Merging multi-agent recommendations"
        })
        all_recs = []
        for agent_id, output in agent_outputs.items():
            for rec_data in output.get("recommendations", []):
                all_recs.append(AgentRecommendation(**rec_data))
        merged_recs = self.recommendation_merger.merge_recommendations(all_recs)

        # 6. Finalization
        self.session_manager.log_event(session_id, {
            "type": "COORDINATION_COMPLETE", 
            "agent": "System", 
            "activity": "Multi-agent coordination cycle finalized"
        })
        
        return {
            "session_id": session_id,
            "conflicts": [c.model_dump() for c in conflicts],
            "consensus": consensus.model_dump(),
            "recommendations": [r.model_dump() for r in merged_recs],
            "reasoning": self.reasoning_engine.merge_reasoning().model_dump(),
            "timeline": session.event_timeline
        }

    def _execute_agent(self, agent_id: str, design_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes a single agent and captures its output.
        """
        agent = interior_agent_registry.get_agent(agent_id)
        if agent and hasattr(agent, "execute"):
            try:
                return agent.execute(design_data)
            except Exception as e:
                return {
                    "traces": [{"agent_id": agent_id, "step": "Error", "logic": f"Execution failed: {str(e)}", "confidence": 0.0}],
                    "recommendations": []
                }
        
        # Fallback/Mock for registry placeholders
        return {
            "traces": [{
                "agent_id": agent_id, 
                "step": "Simulation", 
                "logic": f"Simulated {agent_id} response based on design context", 
                "confidence": 0.85
            }],
            "recommendations": []
        }

# Global singleton
coordination_engine = CoordinationEngine()
