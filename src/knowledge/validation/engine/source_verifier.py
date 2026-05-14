from typing import List, Dict, Any
from src.knowledge.validation.models.validation_model import ValidationIssue

class SourceVerifier:
    """
    Verifies that all knowledge entries have valid source and jurisdiction metadata.
    """
    def __init__(self, entries: List[Any]):
        self.entries = entries

    def verify_sources(self) -> List[ValidationIssue]:
        issues = []
        for entry in self.entries:
            is_dict = isinstance(entry, dict)
            mid = entry.get('memory_id') if is_dict else getattr(entry, 'memory_id', None)
            source = entry.get('source') if is_dict else getattr(entry, 'source', None)
            version = entry.get('version') if is_dict else getattr(entry, 'version', None)
            
            # 1. Missing Source
            if not source or source == "unknown":
                issues.append(ValidationIssue(
                    issue_type="SOURCE_MISSING",
                    target_id=str(mid),
                    severity="HIGH",
                    description="Memory entry is missing a valid source attribution.",
                    suggested_action="Assign a valid source (e.g., NBC 2016)."
                ))

            # 2. Missing Version
            if not version:
                issues.append(ValidationIssue(
                    issue_type="VERSION_MISSING",
                    target_id=str(mid),
                    severity="MEDIUM",
                    description="Memory entry is missing version information.",
                    suggested_action="Add version tracking to this entry."
                ))

            # 3. Check rule metadata for jurisdiction
            metadata = entry.get('metadata', {}) if is_dict else getattr(entry, 'metadata', {})
            rule_data = metadata.get('rule_data', {})
            jurisdiction = rule_data.get('jurisdiction')
            
            if not jurisdiction and (entry.get('knowledge_type') if is_dict else getattr(entry, 'knowledge_type', '')) == "RULE":
                issues.append(ValidationIssue(
                    issue_type="JURISDICTION_MISSING",
                    target_id=str(mid),
                    severity="HIGH",
                    description="Rule entry is missing jurisdiction metadata.",
                    suggested_action="Specify the jurisdiction (NBC, UDCPR, etc.)."
                ))

        return issues
