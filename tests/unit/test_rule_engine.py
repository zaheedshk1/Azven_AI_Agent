import pytest
from src.core.rule_engine.engine import RuleEngine
from src.core.contracts.types import VerdictResult

def test_rule_engine_evaluation(tmp_path):
    # Setup temporary rules directory
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()
    
    rule_content = """
    {
      "rule_id": "TEST_001",
      "element": "test_param",
      "condition": {"env": "prod"},
      "min_value": 10,
      "unit": "units"
    }
    """
    rule_file = rules_dir / "test_rule.json"
    rule_file.write_text(rule_content)

    engine = RuleEngine(str(rules_dir))
    
    # Test case: Pass
    results = engine.evaluate("test_param", 15, {"env": "prod"})
    assert len(results) == 1
    assert results[0].is_allowed is True
    assert "Requirement met" in results[0].reason

    # Test case: Fail
    results = engine.evaluate("test_param", 5, {"env": "prod"})
    assert len(results) == 1
    assert results[0].is_allowed is False
    assert "FAIL" in results[0].reason

    # Test case: Context mismatch (no rule applied)
    results = engine.evaluate("test_param", 5, {"env": "dev"})
    assert len(results) == 0

    # Test case: Insufficient data
    results = engine.evaluate("test_param", None, {"env": "prod"})
    assert len(results) == 1
    assert results[0].is_allowed is False
    assert "INSUFFICIENT_DATA" in results[0].reason

def test_corridor_rule():
    # Test with the actual sample rule
    engine = RuleEngine("config/rules/architecture")
    
    # 1. Test without jurisdiction (defaults to strictest: UDCPR @ 1200)
    # Fail @ 1000 because UDCPR is 1200
    results = engine.evaluate("corridor_width", 1000, {"building_type": "residential"})
    assert results[0].is_allowed is False
    assert "UDCPR_2020_6.1" in results[0].applied_rules

    # Pass @ 1300
    results = engine.evaluate("corridor_width", 1300, {"building_type": "residential"})
    assert results[0].is_allowed is True
    
    # 2. Test with NBC jurisdiction (NBC @ 900)
    # Pass @ 1000
    results = engine.evaluate("corridor_width", 1000, {"building_type": "residential", "jurisdiction": "NBC"})
    assert results[0].is_allowed is True
    assert "NBC_2016_4.2" in results[0].applied_rules

    # Fail @ 800
    results = engine.evaluate("corridor_width", 800, {"building_type": "residential", "jurisdiction": "NBC"})
    assert results[0].is_allowed is False
    assert "NBC_2016_4.2" in results[0].applied_rules

def test_occupancy_based_intelligence():
    engine = RuleEngine("config/rules/architecture")
    
    # Low occupancy (< 101) -> Uses standard NBC rule (900mm) if NBC selected
    results = engine.evaluate("corridor_width", 1000, {
        "building_type": "residential", 
        "jurisdiction": "NBC",
        "occupancy": 50
    })
    assert results[0].is_allowed is True
    assert "NBC_2016_4.2" in results[0].applied_rules

    # High occupancy (> 100) -> Uses high occupancy rule (1200mm)
    results = engine.evaluate("corridor_width", 1000, {
        "building_type": "residential", 
        "jurisdiction": "NBC",
        "occupancy": 150
    })
    assert results[0].is_allowed is False
    assert "NBC_2016_4.2_HIGH_OCCUPANCY" in results[0].applied_rules
    assert "1200mm" in results[0].reason
