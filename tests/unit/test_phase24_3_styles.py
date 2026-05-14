import pytest
from src.interior_ai.styles.style_catalog import StyleCatalog
from src.interior_ai.ontology.style_types import InteriorStyle

def test_style_catalog_initialization():
    catalog = StyleCatalog()
    assert len(catalog.list_styles()) > 0
    assert InteriorStyle.LUXURY in catalog.list_styles()
    assert InteriorStyle.MINIMALIST in catalog.list_styles()

def test_get_style_definition():
    catalog = StyleCatalog()
    style_def = catalog.get_style(InteriorStyle.LUXURY)
    assert style_def.name == "Modern Luxury"
    assert "Marble" in style_def.preferred_materials
    assert "#D4AF37" in style_def.primary_palette
