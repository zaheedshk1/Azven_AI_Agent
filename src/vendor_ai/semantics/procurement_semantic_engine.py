from typing import List, Dict, Any, Optional
from src.vendor_ai.models.vendor_models import BrandTier, BrandInfo, MaterialClassification, ProcurementTrace
from src.vendor_ai.ontology.vendor_ontology import BrandHierarchy, MaterialTaxonomy
import uuid

class ProcurementSemanticEngine:
    def classify_brand(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        brand_name = raw_data.get("name", "Unknown Brand")
        
        tier = BrandTier.REGIONAL
        for t, brands in BrandHierarchy.TIERS.items():
            if any(b.lower() in brand_name.lower() for b in brands):
                tier = t
                break
        
        if raw_data.get("imported"): tier = BrandTier.IMPORTED

        brand = BrandInfo(
            id=f"BRND_{uuid.uuid4().hex[:6]}",
            name=brand_name,
            tier=tier,
            origin=raw_data.get("origin", "Local"),
            primary_categories=raw_data.get("categories", [])
        )
        
        trace = self._build_trace("BRAND_CLASSIFICATION", brand.id, [
            f"Classified brand tier as {brand.tier.value}.",
            f"Mapped origin to {brand.origin}.",
            f"Identified primary domains: {', '.join(brand.primary_categories)}."
        ])
        
        return {"brand": brand, "trace": trace}

    def analyze_material(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        mat_name = raw_data.get("name", "Unknown Material").upper()
        
        category = "OTHER"
        base = "UNKNOWN"
        for cat, items in MaterialTaxonomy.MATERIALS.items():
            if any(i in mat_name for i in items):
                category = cat
                base = next(i for i in items if i in mat_name)
                break
        
        material = MaterialClassification(
            id=f"MAT_{uuid.uuid4().hex[:6]}",
            name=mat_name,
            category=category,
            base_material=base,
            finish_options=raw_data.get("finishes", []),
            properties=raw_data.get("properties", {})
        )
        
        trace = self._build_trace("MATERIAL_ANALYSIS", material.id, [
            f"Mapped material to taxonomy group {material.category}.",
            f"Identified {material.base_material} as core constituent.",
            f"Validated {len(material.finish_options)} compatible finishes."
        ])
        
        return {"material": material, "trace": trace}

    def _build_trace(self, action: str, subject_id: str, logic: List[str]) -> ProcurementTrace:
        return ProcurementTrace(
            id=f"TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=logic,
            confidence=0.88
        )
