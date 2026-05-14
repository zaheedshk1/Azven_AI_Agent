from src.core.jurisdiction.schema import Jurisdiction

class JurisdictionDetector:
    def __init__(self):
        self.keywords = {
            Jurisdiction.UDCPR: ["udcpr", "maharashtra", "state dcr"],
            Jurisdiction.LOCAL: ["local", "bylaw", "municipal", "pcmc", "pmc"],
            Jurisdiction.NBC: ["nbc", "national building code", "india"]
        }

    def detect(self, query: str, context: dict = None) -> Jurisdiction:
        query_lower = query.lower()
        
        # 1. Check query for explicit keywords
        for j, kws in self.keywords.items():
            if any(kw in query_lower for kw in kws):
                return j
        
        # 2. Check context
        if context and context.get("jurisdiction"):
            return Jurisdiction.from_str(context["jurisdiction"])
            
        # 3. Default
        return Jurisdiction.NBC
