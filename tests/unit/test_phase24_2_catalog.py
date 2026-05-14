import pytest
from src.interior_ai.furniture.furniture_catalog import FurnitureCatalog

def test_furniture_catalog_structure():
    catalog = FurnitureCatalog.get_catalog()
    assert "KING_BED" in catalog
    assert "SOFA_3_SEATER" in catalog
    assert catalog["KING_BED"]["category"] == "BEDROOM"
    assert catalog["SOFA_3_SEATER"]["dimensions"]["width"] == 2100

def test_furniture_dimensions_retrieval():
    dims = FurnitureCatalog.get_dimensions("KING_BED")
    assert dims.width == 1980
    assert dims.clearance_front == 900
