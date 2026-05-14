from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import ProductMetadata, ProductAnalysis, PricingTier, ProcurementTrace
from src.vendor_ai.ontology.vendor_ontology import VendorOntology, MaterialTaxonomy
import uuid

class ProductClassifier:
    def classify(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        product_id = raw_data.get("id", f"PROD_{uuid.uuid4().hex[:6]}")
        name = raw_data.get("name", "Unknown Product")
        
        analysis = ProductAnalysis(
            category=self._infer_category(raw_data),
            subcategory=raw_data.get("subcategory", "GENERAL"),
            material=self._infer_material(raw_data),
            finish=raw_data.get("finish", "MATTE"),
            durability=raw_data.get("durability", "HIGH"),
            maintenance_level=raw_data.get("maintenance", "LOW"),
            pricing_tier=self._infer_tier(raw_data),
            warranty_years=float(raw_data.get("warranty", 1.0)),
            moisture_resistance=raw_data.get("moisture_resistance", False),
            sustainability_score=float(raw_data.get("sustainability", 0.5)),
            compatibility_tags=raw_data.get("tags", []),
            lead_time_days=int(raw_data.get("lead_time", 7))
        )
        
        product = ProductMetadata(
            id=product_id,
            name=name,
            vendor_id=raw_data.get("vendor_id", "UNKNOWN"),
            analysis=analysis,
            specifications=raw_data.get("specifications", {})
        )
        
        trace = self._build_trace(product)
        
        return {
            "product": product,
            "trace": trace
        }

    def _infer_category(self, data: Dict[str, Any]) -> str:
        name = data.get("name", "").upper()
        for cat, subcats in VendorOntology.CATEGORIES.items():
            if cat in name or any(s in name for s in subcats):
                return cat
        return "HARDWARE"

    def _infer_material(self, data: Dict[str, Any]) -> str:
        name = data.get("name", "").upper()
        for group, items in MaterialTaxonomy.MATERIALS.items():
            for item in items:
                if item in name: return item
        return "COMPOSITE"

    def _infer_tier(self, data: Dict[str, Any]) -> PricingTier:
        tags = [t.upper() for t in data.get("tags", [])]
        if "LUXURY" in tags: return PricingTier.LUXURY
        if "PREMIUM" in tags: return PricingTier.PREMIUM
        return PricingTier.BUDGET

    def _build_trace(self, product: ProductMetadata) -> ProcurementTrace:
        logic = [
            f"Categorized as {product.analysis.category} based on semantic keyword matching.",
            f"Identified {product.analysis.material} as base material.",
            f"Assigned {product.analysis.pricing_tier.value} tier with {product.analysis.warranty_years} year warranty logic."
        ]
        return ProcurementTrace(
            id=f"TRACE_{uuid.uuid4().hex[:8]}",
            action="PRODUCT_CLASSIFICATION",
            subject_id=product.id,
            logic_chain=logic,
            confidence=0.9
        )
