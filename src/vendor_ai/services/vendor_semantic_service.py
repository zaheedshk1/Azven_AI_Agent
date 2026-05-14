from typing import List, Dict, Any
from src.vendor_ai.semantics.vendor_classifier import VendorClassifier
from src.vendor_ai.semantics.product_classifier import ProductClassifier
from src.vendor_ai.semantics.procurement_semantic_engine import ProcurementSemanticEngine
from src.vendor_ai.ontology.vendor_ontology import VendorOntology

class VendorSemanticService:
    """Central service for vendor and product semantic intelligence."""
    
    def __init__(self):
        self.vendor_classifier = VendorClassifier()
        self.product_classifier = ProductClassifier()
        self.procurement_engine = ProcurementSemanticEngine()

    def analyze_vendor_profile(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        result = self.vendor_classifier.classify(raw_data)
        return {
            "profile": result["profile"].model_dump(),
            "trace": result["trace"].model_dump()
        }

    def classify_product(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        result = self.product_classifier.classify(raw_data)
        return {
            "product": result["product"].model_dump(),
            "trace": result["trace"].model_dump()
        }

    def analyze_material(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        result = self.procurement_engine.analyze_material(raw_data)
        return {
            "material": result["material"].model_dump(),
            "trace": result["trace"].model_dump()
        }

    def classify_brand(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        result = self.procurement_engine.classify_brand(raw_data)
        return {
            "brand": result["brand"].model_dump(),
            "trace": result["trace"].model_dump()
        }

    def get_ontology_categories(self) -> Dict[str, List[str]]:
        return VendorOntology.CATEGORIES

# Global singleton
vendor_semantic_service = VendorSemanticService()
