from enum import Enum
from typing import Optional

class Jurisdiction(Enum):
    NBC = "NBC"
    UDCPR = "UDCPR"
    LOCAL = "LOCAL"

    @classmethod
    def from_str(cls, val: str) -> "Jurisdiction":
        val = val.upper()
        if "UDCPR" in val: return cls.UDCPR
        if "LOCAL" in val or "BYLAW" in val: return cls.LOCAL
        return cls.NBC
