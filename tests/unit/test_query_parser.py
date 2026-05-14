import pytest
from src.core.query_parser.parser import QueryParser

def test_query_parser_architecture():
    parser = QueryParser()
    query = "Is 850mm corridor ok for residential?"
    parsed = parser.parse(query)
    
    assert parsed.domain == "architecture"
    assert parsed.intent == "validate"
    assert parsed.parameters["corridor_width"] == 850
    assert parsed.parameters["building_type"] == "residential"
    # Missing fields for architecture are staircase_width and occupancy
    assert "staircase_width" in parsed.missing_fields
    assert "occupancy" in parsed.missing_fields

def test_query_parser_legal():
    parser = QueryParser()
    query = "Check 15 days notice period for employment contract"
    parsed = parser.parse(query)
    
    assert parsed.domain == "legal"
    assert parsed.parameters["notice_period_days"] == 15
    assert parsed.parameters["contract_type"] == "employment"
    assert "termination_clause_present" in parsed.missing_fields

def test_query_parser_finance():
    parser = QueryParser()
    query = "Validate budget 100 lakhs and estimated cost 120 lakhs with 10% contingency"
    parsed = parser.parse(query)
    
    assert parsed.domain == "finance"
    assert parsed.parameters["project_budget_lakhs"] == 100
    assert parsed.parameters["estimated_cost_lakhs"] == 120
    assert parsed.parameters["contingency_percent"] == 10
    assert len(parsed.missing_fields) == 0

def test_query_parser_ambiguous():
    parser = QueryParser()
    query = "Hello"
    parsed = parser.parse(query)
    
    assert parsed.domain is None
    assert parsed.intent == "validate" # Default
    assert len(parsed.parameters) == 0
