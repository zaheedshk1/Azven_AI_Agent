from typing import List, Dict, Any
from src.vendor_ai.compatibility.material_compatibility_engine import MaterialCompatibilityEngine
from src.vendor_ai.compatibility.finish_compatibility_engine import FinishCompatibilityEngine
from src.vendor_ai.compatibility.structural_compatibility_engine import StructuralCompatibilityEngine
from src.vendor_ai.compatibility.environmental_compatibility_engine import EnvironmentalCompatibilityEngine
from src.vendor_ai.compatibility.brand_compatibility_engine import BrandCompatibilityEngine
from src.vendor_ai.compatibility.functional_compatibility_engine import FunctionalCompatibilityEngine
from src.vendor_ai.compatibility.installation_dependency_engine import InstallationDependencyEngine
from src.vendor_ai.compatibility.emotional_harmony_engine import EmotionalHarmonyEngine
from src.vendor_ai.compatibility.conflict_detection_engine import ConflictDetectionEngine

class CompatibilityService:
    def __init__(self):
        self.material_engine = MaterialCompatibilityEngine()
        self.finish_engine = FinishCompatibilityEngine()
        self.structural_engine = StructuralCompatibilityEngine()
        self.environmental_engine = EnvironmentalCompatibilityEngine()
        self.brand_engine = BrandCompatibilityEngine()
        self.functional_engine = FunctionalCompatibilityEngine()
        self.installation_engine = InstallationDependencyEngine()
        self.emotional_engine = EmotionalHarmonyEngine()
        self.conflict_engine = ConflictDetectionEngine()

    def check_materials(self, mat_a: Dict[str, Any], mat_b: Dict[str, Any]) -> Dict[str, Any]:
        return self.material_engine.check_material_compatibility(mat_a, mat_b)

    def check_finishes(self, fin_a: Dict[str, Any], fin_b: Dict[str, Any]) -> Dict[str, Any]:
        return self.finish_engine.check_finish_compatibility(fin_a, fin_b)

    def check_structural(self, product: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        return self.structural_engine.check_structural_compatibility(product, context)

    def check_environmental(self, product: Dict[str, Any], environment: Dict[str, Any]) -> Dict[str, Any]:
        return self.environmental_engine.check_environmental_compatibility(product, environment)

    def check_brands(self, brand_a: Dict[str, Any], brand_b: Dict[str, Any]) -> Dict[str, Any]:
        return self.brand_engine.check_brand_compatibility(brand_a, brand_b)

    def check_functional(self, prod_a: Dict[str, Any], prod_b: Dict[str, Any]) -> Dict[str, Any]:
        return self.functional_engine.check_functional_compatibility(prod_a, prod_b)

    def check_installations(self, products: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.installation_engine.check_installation_dependencies(products)

    def check_emotional_harmony(self, products: List[Dict[str, Any]], mood: str) -> Dict[str, Any]:
        return self.emotional_engine.calculate_emotional_harmony(products, mood)

    def check_conflicts(self, products: List[Dict[str, Any]], context: Dict[str, Any]) -> Dict[str, Any]:
        return self.conflict_engine.detect_conflicts(products, context)
