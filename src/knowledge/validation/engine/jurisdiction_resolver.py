from typing import List, Dict, Any, Optional

class JurisdictionResolver:
    """
    Resolves conflicts based on jurisdiction priority hierarchy.
    Priority: LOCAL > UDCPR > NBC > GLOBAL_REFERENCE
    """
    PRIORITY = {
        "LOCAL": 40,
        "UDCPR": 30,
        "NBC": 20,
        "GLOBAL_REFERENCE": 10,
        "DEFAULT": 0
    }

    @classmethod
    def resolve_winner(cls, jurisdiction_a: str, jurisdiction_b: str) -> Optional[int]:
        """
        Returns 1 if jurisdiction_a wins, 2 if jurisdiction_b wins, 0 if equal.
        """
        p_a = cls.PRIORITY.get(jurisdiction_a.upper(), cls.PRIORITY["DEFAULT"])
        p_b = cls.PRIORITY.get(jurisdiction_b.upper(), cls.PRIORITY["DEFAULT"])

        if p_a > p_b:
            return 1
        elif p_b > p_a:
            return 2
        else:
            return 0

    @classmethod
    def get_priority_score(cls, jurisdiction: str) -> int:
        return cls.PRIORITY.get(jurisdiction.upper(), cls.PRIORITY["DEFAULT"])
