from typing import List, Dict, Any
from src.vendor_ai.models.vendor_models import VendorType, ProductAnalysis, BrandTier

class VendorOntology:
    TYPES = [v.value for v in VendorType]
    
    CATEGORIES = {
        "FLOORING": ["VITRIFIED", "MARBLE", "WOODEN", "GRANITE", "VINYL", "TILE"],
        "WALL_FINISHES": ["PAINT", "WALLPAPER", "PANELING", "TEXTURE", "CLADDING"],
        "LIGHTING": ["AMBIENT", "TASK", "ACCENT", "DECORATIVE", "OUTDOOR", "LIGHT", "LED", "COVE"],
        "FURNITURE": ["SOFA", "BED", "DINING", "WARDROBE", "STORAGE"],
        "MODULAR_KITCHEN": ["CABINETS", "HARDWARE", "COUNTERTOP", "ACCESSORIES"],
        "SANITARY": ["FIXTURES", "TILES", "PLUMBING", "ACCESSORIES"],
        "ELECTRICAL": ["SWITCHES", "WIRING", "AUTOMATION", "PANELS"],
        "DECOR": ["ARTIFACTS", "RUGS", "CURTAINS", "ART"],
        "HARDWARE": ["LOCKS", "HANDLES", "FITTINGS", "CHANNELS"]
    }

class MaterialTaxonomy:
    MATERIALS = {
        "WOOD_DERIVATIVES": ["PLYWOOD", "MDF", "HDF", "PARTICLE_BOARD"],
        "SURFACE_FINISHES": ["VENEER", "LAMINATE", "ACRYLIC", "PU_PAINT"],
        "NATURAL_STONE": ["MARBLE", "GRANITE", "QUARTZ", "SLATE"],
        "METALS": ["BRASS", "STEEL", "ALUMINUM", "COPPER"],
        "OTHERS": ["GLASS", "GYPSUM", "CORIAN", "FABRIC"]
    }

class BrandHierarchy:
    TIERS = {
        BrandTier.LUXURY: ["Hacker", "Poggenpohl", "Poliform", "B&B Italia", "Kohler Signature"],
        BrandTier.PREMIUM: ["Sleek", "Godrej Interio", "Hafele", "Jaquar", "Asian Paints Royal"],
        BrandTier.BUDGET: ["Action TESA", "Greenlam", "CenturyPly", "Cera", "Anchor"]
    }
