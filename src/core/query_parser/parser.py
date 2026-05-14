import re
from typing import List, Dict, Any, Optional
from src.core.contracts.types import ParsedQuery

class QueryParser:
    def __init__(self):
        self.domain_keywords = {
            "architecture": ["corridor", "staircase", "room", "building", "width", "height", "residential", "commercial"],
            "legal": ["contract", "clause", "legal", "compliance", "law", "regulation", "notice", "termination", "employment"],
            "finance": ["cost", "budget", "price", "estimate", "expense", "revenue", "lakhs", "contingency"]
        }
        
        self.intent_keywords = {
            "validate": ["validate", "check", "ok", "compliant", "allowed", "requirement", "verify"],
            "calculate": ["calculate", "total", "how much", "sum", "estimate"],
            "explain": ["explain", "why", "how", "details", "source", "citation"]
        }

        self.required_fields = {
            "architecture": ["corridor_width", "staircase_width", "building_type", "occupancy"],
            "legal": ["contract_type", "notice_period_days", "termination_clause_present"],
            "finance": ["project_budget_lakhs", "estimated_cost_lakhs", "contingency_percent"]
        }

    def parse(self, query: str) -> ParsedQuery:
        query_lower = query.lower()
        
        # 1. Detect Domain
        domain = None
        for d, keywords in self.domain_keywords.items():
            if any(kw in query_lower for kw in keywords):
                domain = d
                break

        # 2. Detect Intent
        intent = "validate" # Default
        for i, keywords in self.intent_keywords.items():
            if any(kw in query_lower for kw in keywords):
                intent = i
                break

        # 3. Extract Parameters
        parameters = {}
        
        # Multi-Width extraction
        width_matches = list(re.finditer(r"(\d+)\s*(mm|m|meters|cm)", query_lower))
        for match in width_matches:
            val = int(match.group(1))
            pos = match.start()
            end = match.end()
            
            # Look around (20 chars before and after)
            context = query_lower[max(0, pos-25):min(len(query_lower), end+25)]
            
            if "staircase" in context:
                parameters["staircase_width"] = val
            elif "corridor" in context:
                parameters["corridor_width"] = val
            else:
                if "corridor_width" not in parameters:
                    parameters["corridor_width"] = val
                elif "staircase_width" not in parameters:
                    parameters["staircase_width"] = val

        # Occupancy extraction
        occ_match = re.search(r"(\d+)\s*(occupancy|people|persons)", query_lower)
        if occ_match:
            parameters["occupancy"] = int(occ_match.group(1))

        # days -> notice period
        days_match = re.search(r"(\d+)\s*days", query_lower)
        if days_match:
            parameters["notice_period_days"] = int(days_match.group(1))

        # money -> budget/cost
        money_matches = list(re.finditer(r"(\d+)\s*(lakhs|l|k)", query_lower))
        for match in money_matches:
            val = int(match.group(1))
            pos = match.start()
            end = match.end()
            context = query_lower[max(0, pos-25):min(len(query_lower), end+25)]
            if "budget" in context:
                parameters["project_budget_lakhs"] = val
            elif "cost" in context or "estimated" in context:
                parameters["estimated_cost_lakhs"] = val

        # percentages
        percent_match = re.search(r"(\d+)\s*%", query_lower)
        if percent_match:
            parameters["contingency_percent"] = int(percent_match.group(1))

        # types
        if "residential" in query_lower: parameters["building_type"] = "residential"
        elif "commercial" in query_lower: parameters["building_type"] = "commercial"

        if "employment" in query_lower: parameters["contract_type"] = "employment"
        elif "rental" in query_lower: parameters["contract_type"] = "rental"

        # Boolean markers
        if "termination" in query_lower and ("clause" in query_lower or "present" in query_lower):
            parameters["termination_clause_present"] = True

        # fallback: generic numbers if nothing else matched for numbers
        if not parameters:
            generic_num_match = re.search(r"\b(\d+)\b", query_lower)
            if generic_num_match:
                parameters["generic_number"] = int(generic_num_match.group(1))

        # 4. Missing Fields
        missing_fields = []
        if domain in self.required_fields:
            for field in self.required_fields[domain]:
                if field not in parameters:
                    missing_fields.append(field)

        return ParsedQuery(
            original_query=query,
            domain=domain,
            intent=intent,
            parameters=parameters,
            missing_fields=missing_fields
        )
