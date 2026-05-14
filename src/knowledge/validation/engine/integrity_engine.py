import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from src.knowledge.validation.models.integrity_model import IntegrityModel
from src.knowledge.validation.models.validation_model import ValidationModel, ValidationIssue
from src.knowledge.validation.engine.conflict_detector import ConflictDetector
from src.knowledge.validation.engine.duplicate_detector import DuplicateDetector
from src.knowledge.validation.engine.source_verifier import SourceVerifier
from src.knowledge.validation.engine.consistency_scanner import ConsistencyScanner
from src.knowledge.memory.engine.memory_engine import MemoryEngine

class IntegrityEngine:
    """
    Orchestrates the entire knowledge validation process and generates integrity reports.
    """
    def __init__(self, memory_engine: Optional[MemoryEngine] = None):
        self.memory_engine = memory_engine or MemoryEngine()
        self.report_dir = "src/knowledge/validation/reports"
        os.makedirs(self.report_dir, exist_ok=True)

    def validate_knowledge_base(self) -> IntegrityModel:
        entries = self.memory_engine.store.list_entries()
        
        # 1. Detect Conflicts
        rules = [e.metadata.get('rule_data') for e in entries if e.knowledge_type == "RULE"]
        rules = [r for r in rules if r] # filter None
        conflict_detector = ConflictDetector(rules)
        conflicts = conflict_detector.detect_conflicts()
        
        # 2. Detect Duplicates
        duplicate_detector = DuplicateDetector(entries)
        duplicate_issues = duplicate_detector.detect_duplicates()
        
        # 3. Verify Sources
        source_verifier = SourceVerifier(entries)
        source_issues = source_verifier.verify_sources()
        
        # 4. Scan Consistency
        scanner = ConsistencyScanner(entries, self.memory_engine.semantic_engine)
        consistency_issues = scanner.scan_consistency()

        # Compile issues
        all_issues = duplicate_issues + source_issues + consistency_issues
        
        # Calculate Integrity Score
        integrity_score = self._calculate_score(len(entries), all_issues, conflicts)
        
        # Create Integrity Model
        integrity = IntegrityModel(
            integrity_score=integrity_score,
            validated_rules_count=len(rules),
            duplicates_count=len(duplicate_issues),
            conflicts_count=len(conflicts),
            resolved_conflicts_count=len([c for c in conflicts if c.winner]),
            invalid_sources_count=len([i for i in source_issues if i.issue_type == "SOURCE_MISSING"]),
            certified=(integrity_score >= 0.95 and len(conflicts) == len([c for c in conflicts if c.winner])),
            details={
                "conflicts": [c.model_dump() for c in conflicts],
                "issues": [i.model_dump() for i in all_issues]
            }
        )
        
        self._save_report(integrity)
        return integrity

    def _calculate_score(self, total_entries: int, issues: List[ValidationIssue], conflicts: List[Any]) -> float:
        if total_entries == 0:
            return 1.0
        
        penalty = 0.0
        for issue in issues:
            if issue.severity == "HIGH":
                penalty += 0.05
            elif issue.severity == "MEDIUM":
                penalty += 0.02
            else:
                penalty += 0.005
        
        # Unresolved conflicts are heavy penalties
        unresolved = len([c for c in conflicts if not c.winner])
        penalty += unresolved * 0.1
        
        return max(0.0, 1.0 - penalty)

    def _save_report(self, integrity: IntegrityModel):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = os.path.join(self.report_dir, f"knowledge_validation_report_{timestamp}.json")
        
        with open(report_path, 'w') as f:
            json.dump(integrity.model_dump(), f, indent=2, default=str)
        
        # Also update latest
        latest_path = os.path.join(self.report_dir, "knowledge_validation_report_latest.json")
        with open(latest_path, 'w') as f:
            json.dump(integrity.model_dump(), f, indent=2, default=str)
