from typing import List, Dict, Any

class PricingCatalog:
    CATALOG = [
        {
            "id": "MAT_MARBLE_ITALIAN",
            "name": "Italian Statuario Marble",
            "category": "NATURAL_STONE",
            "base_price_sqft": 850,
            "unit": "SQFT",
            "brand_tier": "LUXURY",
            "vendor_type": "IMPORTED_SUPPLIER"
        },
        {
            "id": "MAT_MARBLE_INDIAN",
            "name": "Indian Statuario Marble",
            "category": "NATURAL_STONE",
            "base_price_sqft": 450,
            "unit": "SQFT",
            "brand_tier": "PREMIUM",
            "vendor_type": "LOCAL_SUPPLIER"
        },
        {
            "id": "MAT_PLY_TEAK",
            "name": "Solid Teak Wood",
            "category": "WOOD_DERIVATIVES",
            "base_price_sqft": 1200,
            "unit": "SQFT",
            "brand_tier": "LUXURY",
            "vendor_type": "MANUFACTURER"
        },
        {
            "id": "MAT_VENEER_TEAK",
            "name": "Teak Veneer on HDHMR",
            "category": "WOOD_DERIVATIVES",
            "base_price_sqft": 350,
            "unit": "SQFT",
            "brand_tier": "PREMIUM",
            "vendor_type": "MANUFACTURER"
        }
    ]

    @classmethod
    def get_product(cls, product_id: str) -> Dict[str, Any]:
        return next((p for p in cls.CATALOG if p["id"] == product_id), {})
