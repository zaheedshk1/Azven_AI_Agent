from typing import List, Dict, Any, Optional
from src.validation.semantics.validation_engines import (
    ValidationOrchestratorEngine, ValidationConfidenceEngine,
    FailureLoggingEngine, ValidationRegressionEngine,
    ValidationConsensusEngine, ValidationTraceEngine
)
from src.validation.models.validation_models import (
    ValidationSession, ValidationStatus, ValidationDomain,
    ValidationDataset, ValidationMetrics, ValidationAudit,
    ValidationSeverity
)
import uuid
from datetime import datetime

class ValidationService:
    def __init__(self):
        self.orchestrator = ValidationOrchestratorEngine()
        self.confidence_engine = ValidationConfidenceEngine()
        self.failure_engine = FailureLoggingEngine()
        self.regression_engine = ValidationRegressionEngine()
        self.consensus_engine = ValidationConsensusEngine()
        self.trace_engine = ValidationTraceEngine()
        
        self.sessions: Dict[str, ValidationSession] = {}
        self.datasets: Dict[str, ValidationDataset] = {}

    def create_session(self, dataset_id: str, domain: ValidationDomain) -> ValidationSession:
        session_id = f"VAL_SESS_{uuid.uuid4().hex[:8]}"
        session = ValidationSession(
            id=session_id,
            dataset_id=dataset_id,
            status=ValidationStatus.CREATED,
            domain=domain
        )
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[ValidationSession]:
        return self.sessions.get(session_id)

    def execute_validation(self, session_id: str, domain_data: Dict[str, Any]) -> Dict[str, Any]:
        if session_id not in self.sessions:
            raise ValueError(f"Session {session_id} not found.")
        
        session = self.sessions[session_id]
        session.status = ValidationStatus.RUNNING
        
        result = self.orchestrator.execute_validation(session_id, domain_data)
        
        session.status = result["status"]
        session.completed_at = datetime.now().isoformat()
        
        return result

    def score_performance(self, dimensions: Dict[str, float]) -> Dict[str, Any]:
        return self.confidence_engine.calculate_score(dimensions).model_dump()

    def log_failure(self, failure_type: str, description: str, impact: str, severity: str, trace_id: str) -> Dict[str, Any]:
        fail_severity = ValidationSeverity[severity.upper()]
        return self.failure_engine.log_failure(failure_type, description, impact, fail_severity, trace_id).model_dump()

    def check_regression(self, prev_score: float, curr_score: float, new_failures: List[Dict[str, Any]]) -> Dict[str, Any]:
        from src.validation.models.validation_models import ValidationFailure
        fails = [ValidationFailure(**f) for f in new_failures]
        return self.regression_engine.check_regression(prev_score, curr_score, fails).model_dump()

    def get_traces(self, session_id: str) -> Dict[str, Any]:
        # In a real system, we'd fetch this from a DB. Here we return a mock trace for the session.
        return self.trace_engine.generate_trace(session_id, "SYSTEM_QUERY", ["Auth", "Route", "Process"], ["Verified logic."]).model_dump()

    def get_metrics(self) -> ValidationMetrics:
        return ValidationMetrics(
            total_sessions=len(self.sessions),
            success_rate=0.95,
            avg_confidence_score=88.5,
            critical_failures_count=2,
            regression_count=1,
            domain_performance={ValidationDomain.GEOMETRY: 92.0, ValidationDomain.COMPLIANCE: 85.0}
        )

    def reach_consensus(self, findings: Dict[str, Any]) -> Dict[str, Any]:
        return self.consensus_engine.reach_consensus(findings).model_dump()

    def ingest_dataset(self, project_type: str, domain: ValidationDomain, expected: Dict[str, Any]) -> ValidationDataset:
        dataset_id = f"DATASET_{uuid.uuid4().hex[:6]}"
        dataset = ValidationDataset(
            dataset_id=dataset_id,
            project_type=project_type,
            validation_type=domain,
            expected_result=expected
        )
        self.datasets[dataset_id] = dataset
        return dataset
