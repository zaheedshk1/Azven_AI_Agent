from typing import List, Dict, Any

class VendorComplianceBridge:
    def validate_product_compliance(self, product: Dict[str, Any], zone_requirements: Dict[str, Any]) -> Dict[str, Any]:
        """
        Bridges vendor product data with compliance requirements.
        """
        product_analysis = product.get("analysis", {})
        is_compliant = True
        violations = []
        
        # 1. Moisture Suitability
        if zone_requirements.get("is_wet_area") and not product_analysis.get("moisture_resistance"):
            is_compliant = False
            violations.append("Product not suitable for wet areas.")
            
        # 2. Fire Safety (Mock logic)
        if zone_requirements.get("fire_rating_required") and product_analysis.get("fire_rating", 0) < zone_requirements["fire_rating_required"]:
            is_compliant = False
            violations.append("Product fails fire safety rating for this zone.")
            
        return {
            "product_id": product.get("id"),
            "is_compliant": is_compliant,
            "violations": violations,
            "status": "PASS" if is_compliant else "FAIL"
        }
