import pytest
from src.interior_ai.styles.style_validator import StyleValidator
from src.interior_ai.styles.style_catalog import StyleCatalog
from src.interior_ai.ontology.style_types import InteriorStyle

def test_style_conflict_minimalist_clutter():
    catalog = StyleCatalog()
    validator = StyleValidator(catalog)
    
    # Create 15 elements (exceeds threshold of 10)
    elements = [{"material": "Wood"} for _ in range(15)]
    
    report = validator.validate_consistency(InteriorStyle.MINIMALIST, elements)
    assert report.is_consistent is False
    assert any("clutter" in v.lower() for v in report.violations)

def test_style_conflict_scandinavian_chrome():
    catalog = StyleCatalog()
    validator = StyleValidator(catalog)
    
    elements = [{"material": "Chrome"}]
    
    report = validator.validate_consistency(InteriorStyle.SCANDINAVIAN, elements)
    assert any("chrome" in v.lower() for v in report.violations)
    assert report.consistency_score < 1.0
