from src.interior_ai.coordination.agent_registry import interior_agent_registry
from src.interior_ai.coordination.coordination_models import AgentMetadata, AgentCapability, AgentPriority

# Register Participating Agents
interior_agent_registry.register(
    "GeometryAI",
    None,  # Placeholder for actual agent instance
    AgentMetadata(
        agent_id="GeometryAI",
        capabilities=[AgentCapability.GEOMETRY],
        priority=AgentPriority.HIGH,
        reasoning_channels=["geometry"],
        recommendation_categories=["layout", "clearance"],
        conflict_types=["intersection", "boundary"],
        scoring_influence=0.8
    )
)

interior_agent_registry.register(
    "ComplianceAI",
    None,
    AgentMetadata(
        agent_id="ComplianceAI",
        capabilities=[AgentCapability.COMPLIANCE],
        priority=AgentPriority.CRITICAL,
        reasoning_channels=["compliance"],
        recommendation_categories=["regulatory", "safety"],
        conflict_types=["violation", "egress"],
        scoring_influence=1.0
    )
)

interior_agent_registry.register(
    "InteriorAI",
    None,
    AgentMetadata(
        agent_id="InteriorAI",
        capabilities=[AgentCapability.INTERIOR],
        priority=AgentPriority.MEDIUM,
        reasoning_channels=["interior"],
        recommendation_categories=["style", "furniture", "luxury"],
        conflict_types=["aesthetic", "functionality"],
        scoring_influence=0.7
    )
)

interior_agent_registry.register(
    "BOQAI",
    None,
    AgentMetadata(
        agent_id="BOQAI",
        capabilities=[AgentCapability.BOQ],
        priority=AgentPriority.HIGH,
        reasoning_channels=["boq"],
        recommendation_categories=["cost", "material"],
        conflict_types=["budget", "quantity"],
        scoring_influence=0.9
    )
)

interior_agent_registry.register(
    "RecommendationAI",
    None,
    AgentMetadata(
        agent_id="RecommendationAI",
        capabilities=[AgentCapability.RECOMMENDATION],
        priority=AgentPriority.LOW,
        reasoning_channels=["final"],
        recommendation_categories=["optimization", "enhancement"],
        conflict_types=["alternative"],
        scoring_influence=0.5
    )
)

interior_agent_registry.register(
    "SpatialAI",
    None,
    AgentMetadata(
        agent_id="SpatialAI",
        capabilities=[AgentCapability.SPATIAL],
        priority=AgentPriority.HIGH,
        reasoning_channels=["spatial"],
        recommendation_categories=["circulation", "adjacency"],
        conflict_types=["flow", "bottleneck"],
        scoring_influence=0.85
    )
)

interior_agent_registry.register(
    "DesignStudioAI",
    None,
    AgentMetadata(
        agent_id="DesignStudioAI",
        capabilities=[AgentCapability.DESIGN_STUDIO],
        priority=AgentPriority.MEDIUM,
        reasoning_channels=["studio"],
        recommendation_categories=["workflow", "interaction"],
        conflict_types=["sync"],
        scoring_influence=0.6
    )
)
