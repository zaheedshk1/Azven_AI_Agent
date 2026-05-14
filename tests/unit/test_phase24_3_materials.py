import pytest
from src.interior_ai.styles.material_library import MaterialLibrary

def test_material_library_initialization():
    lib = MaterialLibrary()
    assert len(lib.materials) > 0
    assert "marble_italian" in lib.materials

def test_filter_materials_by_category():
    lib = MaterialLibrary()
    flooring = lib.filter_by_category("FLOORING")
    assert len(flooring) > 0
    assert all(m.category == "FLOORING" for m in flooring)

def test_filter_materials_by_style():
    lib = MaterialLibrary()
    luxury_mats = lib.filter_by_style("LUXURY")
    assert any(m.material_id == "marble_italian" for m in luxury_mats)
