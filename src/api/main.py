import time
import logging
import os
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import router
from src.knowledge.api.routes import router as knowledge_router
from src.knowledge.graph.routes import router as graph_router
from src.knowledge.embedding.routes import router as embedding_router
from src.knowledge.memory.routes import router as memory_router
from src.knowledge.validation.routes import router as validation_router
from src.reasoning.routes import router as reasoning_router
from src.reasoning.context.routes import router as context_router
from src.reasoning.conflicts.routes import router as conflicts_router
from src.reasoning.feedback.routes import router as feedback_router
from src.reasoning.recommendation.routes import router as recommendation_router
from src.reasoning.explainability.routes import router as explainability_router
from src.planning.routes import router as planning_router
from src.planning.constraints.routes import router as constraints_router
from src.planning.layout.routes import router as layout_router
from src.planning.multifloor.routes import router as multifloor_router
from src.agents.mep.routes import router as mep_router
from src.planning.simulation.routes import router as simulation_router
from src.agents.cost.routes import router as cost_router
from src.agents.collaboration.routes import router as collaboration_router
from src.agents.planning.routes import router as agent_planning_router
from src.agents.self_correction.routes import router as self_correction_router
from src.memory.routes import router as memory_router
from src.autonomous.routes import router as autonomous_router
from src.spatial.routes import router as spatial_router
from src.spatial.circulation.routes import router as circulation_router
from src.spatial.constraints.routes import router as constraints_router
from src.spatial.optimization.routes import router as optimization_router
from src.spatial.three_d.routes import router as spatial3d_router
from src.bim.ifc.routes import router as bim_router
from src.bim.semantic.routes import router as bim_semantic_router
from src.bim.validation.routes import router as bim_validation_router
from src.bim.coordination.routes import router as bim_coordination_router
from src.bim.cognitive.routes import router as bim_cognitive_router
from src.ingestion.routes import router as ingestion_router
from src.design_studio_ai.routes import router as studio_router
from src.compliance.realtime.routes import router as realtime_compliance_router
from src.recommendation_engine.recommendation_routes import router as recommendation_router
from src.interior_ai.routes import router as interior_router
from src.interior_ai.routes_furniture import router as interior_furniture_router
from src.interior_ai.routes_style import router as interior_style_router
from src.interior_ai.routes_boq import router as interior_boq_router
from src.interior_ai.routes_studio import router as interior_studio_router
from src.interior_ai.routes_visualization import router as interior_visualization_router
from src.interior_ai.coordination.routes import router as interior_coordination_router
from src.client_ai.routes.client_semantic_routes import router as client_semantic_router
from src.client_ai.routes.questionnaire_routes import router as client_questionnaire_router
from src.client_ai.routes.studio_routes import router as client_studio_router
from src.client_ai.requirements.routes.requirement_routes import router as client_requirement_router
from src.client_ai.spatial.routes.spatial_requirement_routes import router as client_spatial_router
from src.client_ai.memory.routes.memory_routes import router as client_memory_router
from src.client_ai.financial.routes.financial_routes import router as client_financial_router
from src.client_ai.emotional.routes.emotional_routes import router as client_emotional_router
from src.client_ai.recommendation.routes.recommendation_routes import router as client_recommendation_router
from src.client_ai.routes.coordination_routes import router as client_coordination_router
from src.vendor_ai.routes.vendor_routes import router as vendor_router
from src.vendor_ai.routes.recommendation_routes import router as vendor_recommendation_router
from src.vendor_ai.routes.compatibility_routes import router as vendor_compatibility_router
from src.vendor_ai.routes.pricing_routes import router as vendor_pricing_router
from src.vendor_ai.routes.workflow_routes import router as vendor_workflow_router
from src.vendor_ai.routes.coordination_routes import router as vendor_coordination_router
from src.vendor_ai.routes.collaboration_routes import router as vendor_collaboration_router
from src.vendor_ai.routes.realtime_routes import router as vendor_realtime_router
from src.vendor_ai.routes.studio_routes import router as vendor_studio_router
from src.vendor_ai.routes.master_orchestration_routes import router as vendor_master_router
from src.builder_ai.routes.builder_semantic_routes import router as builder_semantic_router
from src.builder_ai.routes.builder_realtime_routes import router as builder_realtime_router
from src.builder_ai.routes.builder_multi_agent_routes import router as builder_multi_agent_router
from src.business_ai.routes.business_semantic_routes import router as business_semantic_router
from src.business_ai.routes.marketing_routes import router as marketing_router
from src.business_ai.routes.crm_routes import router as crm_router
from src.business_ai.routes.proposal_routes import router as proposal_router
from src.business_ai.routes.presentation_routes import router as presentation_router
from src.business_ai.routes.analytics_routes import router as analytics_router
from src.business_ai.routes.communication_routes import router as communication_router
from src.business_ai.routes.realtime_business_routes import router as realtime_business_router
from src.business_ai.routes.business_multi_agent_routes import router as business_multi_agent_router
from src.validation.routes.validation_routes import router as validation_infrastructure_router

# Configure logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api")

app = FastAPI(
    title="Multi-Domain AI Agent API",
    description="API for validating architectural, legal, and financial requirements.",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for demo purposes
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Logging Middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    logger.info(f"Method: {request.method} Path: {request.url.path} Duration: {duration:.2f}s")
    return response

# Include Routes
app.include_router(router)
app.include_router(knowledge_router)
app.include_router(graph_router)
app.include_router(embedding_router)
app.include_router(memory_router)
app.include_router(validation_router)
app.include_router(reasoning_router)
app.include_router(context_router)
app.include_router(conflicts_router)
app.include_router(feedback_router)
app.include_router(recommendation_router)
app.include_router(explainability_router)
app.include_router(planning_router)
app.include_router(constraints_router)
app.include_router(layout_router)
app.include_router(multifloor_router)
app.include_router(mep_router)
app.include_router(simulation_router)
app.include_router(cost_router)
app.include_router(collaboration_router)
app.include_router(agent_planning_router)
app.include_router(self_correction_router)
app.include_router(memory_router)
app.include_router(autonomous_router)
app.include_router(spatial_router)
app.include_router(circulation_router)
app.include_router(constraints_router)
app.include_router(optimization_router)
app.include_router(spatial3d_router)
app.include_router(bim_router)
app.include_router(bim_semantic_router)
app.include_router(bim_validation_router)
app.include_router(bim_coordination_router)
app.include_router(bim_cognitive_router)
app.include_router(ingestion_router)
app.include_router(studio_router)
app.include_router(realtime_compliance_router)
app.include_router(recommendation_router)
app.include_router(interior_router)
app.include_router(interior_furniture_router)
app.include_router(interior_style_router)
app.include_router(interior_boq_router)
app.include_router(interior_studio_router)
app.include_router(interior_visualization_router)
app.include_router(interior_coordination_router)
app.include_router(client_semantic_router)
app.include_router(client_questionnaire_router)
app.include_router(client_studio_router)
app.include_router(client_requirement_router)
app.include_router(client_spatial_router)
app.include_router(client_memory_router)
app.include_router(client_financial_router)
app.include_router(client_emotional_router)
app.include_router(client_recommendation_router)
app.include_router(client_coordination_router)
app.include_router(vendor_router)
app.include_router(vendor_recommendation_router)
app.include_router(vendor_compatibility_router)
app.include_router(vendor_pricing_router)
app.include_router(vendor_workflow_router)
app.include_router(vendor_coordination_router)
app.include_router(vendor_collaboration_router)
app.include_router(vendor_realtime_router)
app.include_router(vendor_studio_router)
app.include_router(vendor_master_router)
app.include_router(builder_semantic_router)
app.include_router(builder_realtime_router)
app.include_router(builder_multi_agent_router)
app.include_router(business_semantic_router)
app.include_router(marketing_router)
app.include_router(crm_router)
app.include_router(proposal_router)
app.include_router(presentation_router)
app.include_router(analytics_router)
app.include_router(communication_router)
app.include_router(realtime_business_router)
app.include_router(business_multi_agent_router)
app.include_router(validation_infrastructure_router)

@app.on_event("startup")
async def startup_event():
    """Perform production-readiness checks on startup."""
    logger.info("Starting production-readiness checks...")
    
    # 1. Initialize Database
    from backend.db.database import init_db
    init_db()
    logger.info("✔ Database initialized")
    
    # 2. Ensure Logs directory exists
    from config.settings import LOG_DIR
    os.makedirs(LOG_DIR, exist_ok=True)
    logger.info("✔ Logging directories verified")
    
    # 3. Verify Agents
    from src.agents.registry import agent_registry
    agents = agent_registry.list_agents()
    logger.info(f"✔ Registered Agents: {agents}")
    
    logger.info("All systems operational.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
