from typing import List
from src.core.contracts.types import Rule
from src.core.jurisdiction.schema import Jurisdiction

class RuleResolver:
    @staticmethod
    def get_priority(source: str) -> int:
        source = source.upper()
        if "LOCAL" in source: return 3
        if "UDCPR" in source: return 2
        if "NBC" in source: return 1
        return 0

    def resolve_conflicts(self, rules: List[Rule]) -> List[Rule]:
        """
        Resolution Logic:
        1. Group by element.
        2. Within group, find the STRICTEST requirement (max of min_values, min of max_values).
        3. If multiple rules define the same strictest value, use Priority (Local > UDCPR > NBC).
        """
        if not rules:
            return []

        grouped = {}
        for r in rules:
            if r.element not in grouped:
                grouped[r.element] = []
            grouped[r.element].append(r)

        resolved = []
        for element, rule_list in grouped.items():
            if len(rule_list) == 1:
                resolved.append(rule_list[0])
                continue

            strictest_rule = rule_list[0]
            for r in rule_list[1:]:
                # Check strictness first
                is_stricter = False
                
                # Compare min_values (higher is stricter)
                if r.min_value is not None:
                    if strictest_rule.min_value is None or r.min_value > strictest_rule.min_value:
                        is_stricter = True
                
                # Compare max_values (lower is stricter)
                if r.max_value is not None:
                    if strictest_rule.max_value is None or r.max_value < strictest_rule.max_value:
                        is_stricter = True

                if is_stricter:
                    strictest_rule = r
                elif self._is_tie(r, strictest_rule):
                    # If tied in strictness, use Priority
                    if self.get_priority(r.source) > self.get_priority(strictest_rule.source):
                        strictest_rule = r
                else:
                    # Current strictest is better or higher priority
                    pass

            resolved.append(strictest_rule)
        
        return resolved

    def _is_tie(self, r1: Rule, r2: Rule) -> bool:
        return r1.min_value == r2.min_value and r1.max_value == r2.max_value
