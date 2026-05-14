from typing import List, Dict, Any, Set
from src.knowledge.validation.models.validation_model import ValidationIssue

class DuplicateDetector:
    """
    Detects duplicates in rules, graph nodes, and embeddings.
    """
    def __init__(self, memory_entries: List[Any]):
        self.entries = memory_entries

    def detect_duplicates(self) -> List[ValidationIssue]:
        issues = []
        seen_checksums: Dict[str, str] = {}
        seen_titles: Dict[str, str] = {}

        for entry in self.entries:
            is_dict = isinstance(entry, dict)
            mid = entry.get('memory_id') if is_dict else getattr(entry, 'memory_id', None)
            checksum = entry.get('checksum') if is_dict else getattr(entry, 'checksum', None)
            
            # Check checksums
            if checksum in seen_checksums:
                issues.append(ValidationIssue(
                    issue_type="DUPLICATE",
                    target_id=str(mid),
                    severity="MEDIUM",
                    description=f"Duplicate content detected via checksum. Same as {seen_checksums[checksum]}",
                    suggested_action="Merge or delete duplicate entry."
                ))
            else:
                seen_checksums[checksum] = mid

            # Semantic Title Check (Basic)
            metadata = entry.get('metadata', {}) if is_dict else getattr(entry, 'metadata', {})
            rule_data = metadata.get('rule_data', {})
            title = rule_data.get('title', '').lower().strip()
            
            if title:
                if title in seen_titles:
                    issues.append(ValidationIssue(
                        issue_type="DUPLICATE",
                        target_id=mid,
                        severity="LOW",
                        description=f"Possible semantic duplicate title: '{title}'. Same as {seen_titles[title]}",
                        suggested_action="Verify if these rules should be merged."
                    ))
                else:
                    seen_titles[title] = mid

        return issues
