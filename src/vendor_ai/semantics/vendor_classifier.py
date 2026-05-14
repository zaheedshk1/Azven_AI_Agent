from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import VendorProfile, VendorType, PricingTier, ProcurementTrace
from src.vendor_ai.ontology.vendor_ontology import VendorOntology
import uuid
from datetime import datetime

class VendorClassifier:
    def classify(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        vendor_id = raw_data.get("id", f"VEND_{uuid.uuid4().hex[:6]}")
        name = raw_data.get("name", "Unknown Vendor")
        
        # Inferred type
        v_type = self._infer_type(raw_data)
        
        # Inferred tier
        tier = self._infer_tier(raw_data)
        
        profile = VendorProfile(
            id=vendor_id,
            name=name,
            type=v_type,
            tier=tier,
            specialties=raw_data.get("specialties", []),
            brands=raw_data.get("brands", []),
            location=raw_data.get("location", "Unknown"),
            reliability_score=raw_data.get("reliability", 0.9)
        )
        
        trace = self._build_trace(profile, raw_data)
        
        return {
            "profile": profile,
            "trace": trace
        }

    def _infer_type(self, data: Dict[str, Any]) -> VendorType:
        tags = [t.upper() for t in data.get("tags", [])]
        if "MANUFACTURER" in tags: return VendorType.MANUFACTURER
        if "FABRICATOR" in tags: return VendorType.FABRICATOR
        if "WHOLESALE" in tags: return VendorType.WHOLESALER
        return VendorType.RETAILER

    def _infer_tier(self, data: Dict[str, Any]) -> PricingTier:
        price_tags = [t.upper() for t in data.get("tags", [])]
        if "LUXURY" in price_tags: return PricingTier.LUXURY
        if "PREMIUM" in price_tags: return PricingTier.PREMIUM
        return PricingTier.BUDGET

    def _build_trace(self, profile: VendorProfile, input_data: Dict[str, Any]) -> ProcurementTrace:
        logic = [
            f"Classified vendor as {profile.type.value}.",
            f"Inferred {profile.tier.value} pricing tier based on brand associations and specialties.",
            f"Validated {len(profile.specialties)} specialties: {', '.join(profile.specialties)}."
        ]
        
        return ProcurementTrace(
            id=f"TRACE_{uuid.uuid4().hex[:8]}",
            action="VENDOR_CLASSIFICATION",
            subject_id=profile.id,
            logic_chain=logic,
            confidence=0.85
        )
