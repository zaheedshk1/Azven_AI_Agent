import pytest
from src.core.jurisdiction.detector import JurisdictionDetector
from src.core.jurisdiction.schema import Jurisdiction
from src.core.jurisdiction.resolver import RuleResolver
from src.core.contracts.types import Rule

def test_jurisdiction_detection():
    detector = JurisdictionDetector()
    assert detector.detect("as per udcpr") == Jurisdiction.UDCPR
    assert detector.detect("local bylaws") == Jurisdiction.LOCAL
    assert detector.detect("residential building") == Jurisdiction.NBC # Default

def test_rule_conflict_priority():
    resolver = RuleResolver()
    
    nbc_rule = Rule(id="nbc", element="width", min_value=900, source="NBC")
    udcpr_rule = Rule(id="udcpr", element="width", min_value=1200, source="UDCPR")
    
    # Priority check: UDCPR (2) > NBC (1)
    resolved = resolver.resolve_conflicts([nbc_rule, udcpr_rule])
    assert len(resolved) == 1
    # Actually, my resolver logic says if p_new > p_current, it switches.
    # And it also checks strictness.
    # 1200 > 900, so UDCPR is both higher priority and stricter.
    assert resolved[0].source == "UDCPR"

def test_strictest_rule_wins():
    resolver = RuleResolver()
    
    rule1 = Rule(id="r1", element="width", min_value=1000, source="NBC")
    rule2 = Rule(id="r2", element="width", min_value=1100, source="LOCAL")
    rule3 = Rule(id="r3", element="width", min_value=900, source="UDCPR")
    
    # Even if UDCPR is priority 2 and NBC is 1, if rule1 is stricter than rule3, 
    # and rule2 is strictest of all (and highest priority).
    resolved = resolver.resolve_conflicts([rule1, rule2, rule3])
    assert resolved[0].min_value == 1100
    assert resolved[0].source == "LOCAL"

def test_nbc_stricter_than_udcpr():
    resolver = RuleResolver()
    # NBC: 1000mm, UDCPR: 900mm -> NBC should win because it's stricter
    nbc = Rule(id="nbc", element="width", min_value=1000, source="NBC")
    udcpr = Rule(id="udcpr", element="width", min_value=900, source="UDCPR")
    
    resolved = resolver.resolve_conflicts([nbc, udcpr])
    assert resolved[0].min_value == 1000
    assert resolved[0].source == "NBC"
