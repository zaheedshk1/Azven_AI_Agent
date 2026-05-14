from typing import List, Dict, Any, Optional
import uuid
from .agent_registry import AgentRegistry
from .agent_router import AgentRouter
from .agent_session_manager import AgentSessionManager
from .agent_memory_bus import AgentMemoryBus
from .agent_message_protocol import AgentMessageProtocol
from .collaborative_reasoning_engine import CollaborativeReasoningEngine
from .agent_dependency_engine import AgentDependencyEngine
from .agent_conflict_resolver import AgentConflictResolver
from .agent_priority_engine import AgentPriorityEngine
from .agent_task_scheduler import AgentTaskScheduler
from .agent_trace_engine import AgentTraceEngine
from ..models.collaboration_models import AgentTask, AgentResponse, AgentWorkflow
from src.agents.registry import agent_registry as global_registry

class CollaborationOrchestrator:
    """
    Main orchestrator for deterministic multi-agent collaboration.
    """
    def __init__(self):
        self.registry = AgentRegistry()
        self.router = AgentRouter(self.registry)
        self.session_manager = AgentSessionManager()
        self.memory_bus = AgentMemoryBus()
        self.reasoning_engine = CollaborativeReasoningEngine()
        self.dependency_engine = AgentDependencyEngine(self.registry)
        self.priority_engine = AgentPriorityEngine(self.registry)
        self.conflict_resolver = AgentConflictResolver(self.priority_engine)
        self.scheduler = AgentTaskScheduler(self.dependency_engine, self.priority_engine)
        self.trace_engine = AgentTraceEngine()
        
        self._initialize_registry()

    def _initialize_registry(self):
        """Registers default agents with collaboration metadata."""
        self.registry.register_metadata("validation", "COMPLIANCE", ["CODE_VALIDATION"], priority=10)
        self.registry.register_metadata("cost", "FINANCE", ["COST_ESTIMATION"], dependencies=["validation"], priority=5)
        self.registry.register_metadata("spatial", "ARCHITECTURE", ["SPATIAL_REASONING"], priority=8)
        self.registry.register_metadata("mep", "ENGINEERING", ["MEP_ANALYSIS"], dependencies=["spatial"], priority=7)
        self.registry.register_metadata("bim_cognitive", "BIM", ["BIM_COGNITION"], dependencies=["validation", "spatial"], priority=9)

    def collaborate(self, request: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes a collaborative workflow based on a request intent.
        """
        # 1. Routing
        target_agent_ids = self.router.route_request(request)
        if not target_agent_ids:
            return {"error": "No agents found for the given request."}

        # 2. Start Trace & Session
        trace_id = self.trace_engine.start_trace(target_agent_ids)
        session_id = self.session_manager.start_session()

        # 3. Create & Schedule Tasks
        tasks = []
        for aid in target_agent_ids:
            tasks.append(AgentTask(
                task_id=str(uuid.uuid4()),
                target_agent=aid,
                action="COLLABORATE",
                payload=payload
            ))
        
        scheduled_tasks = self.scheduler.schedule_tasks(tasks)

        # 4. Execute Tasks Sequentially (Deterministic)
        agent_outputs = {}
        for task in scheduled_tasks:
            self.trace_engine.add_step(trace_id, task.target_agent, "START_TASK", {"payload": task.payload})
            
            # Use global registry to get actual agent instance
            agent_instance = global_registry.get_agent(task.target_agent)
            if agent_instance:
                try:
                    # In a real system, we'd pass shared memory here
                    response = agent_instance.execute(task.payload)
                    agent_outputs[task.target_agent] = response
                    self.memory_bus.push(f"{task.target_agent}_output", response, task.target_agent)
                    self.trace_engine.add_step(trace_id, task.target_agent, "COMPLETED_TASK", {"response": response})
                except Exception as e:
                    self.trace_engine.add_step(trace_id, task.target_agent, "FAILED_TASK", {"error": str(e)})
            else:
                self.trace_engine.add_step(trace_id, task.target_agent, "MISSING_AGENT", {})

        # 5. Conflict Resolution
        resolution = self.conflict_resolver.resolve_conflicts(agent_outputs)

        # 6. Collaborative Reasoning
        insights = self.reasoning_engine.generate_collaborative_insights(agent_outputs)

        # 7. Final Trace
        trace = self.trace_engine.finalize_trace(trace_id, {
            "resolution": resolution,
            "insights": [i.model_dump() for i in insights]
        })

        return {
            "session_id": session_id,
            "trace_id": trace_id,
            "agents_involved": target_agent_ids,
            "resolved_data": resolution["resolved_data"],
            "conflicts": resolution["conflicts"],
            "collaborative_insights": [i.model_dump() for i in insights],
            "trace": trace.model_dump()
        }
