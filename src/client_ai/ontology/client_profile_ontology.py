from typing import List, Dict, Any
from src.client_ai.models.client_models import ClientCategory, LifestyleType, PrivacyLevel

class ClientOntology:
    """Symbolic definitions for client classifications and spatial implications."""
    
    PROFILES = {
        ClientCategory.SINGLE: {
            "lifestyle": [LifestyleType.PRODUCTIVITY, LifestyleType.MINIMALIST],
            "privacy": PrivacyLevel.MODERATE,
            "spatial_focus": ["Studio", "Workstation", "Open Plan"],
            "storage_need": "MEDIUM"
        },
        ClientCategory.COUPLE: {
            "lifestyle": [LifestyleType.SOCIAL, LifestyleType.WELLNESS],
            "privacy": PrivacyLevel.MODERATE,
            "spatial_focus": ["Master Bedroom", "Shared Living", "Dining"],
            "storage_need": "HIGH"
        },
        ClientCategory.NUCLEAR_FAMILY: {
            "lifestyle": [LifestyleType.ENTERTAINMENT, LifestyleType.SOCIAL],
            "privacy": PrivacyLevel.HIGH,
            "spatial_focus": ["Kids Room", "Family Room", "Kitchen"],
            "storage_need": "VERY_HIGH"
        },
        ClientCategory.JOINT_FAMILY: {
            "lifestyle": [LifestyleType.SOCIAL, LifestyleType.ENTERTAINMENT],
            "privacy": PrivacyLevel.HIGH,
            "spatial_focus": ["Large Living", "Multiple Bedrooms", "Pooja Room"],
            "storage_need": "MAXIMUM"
        },
        ClientCategory.LUXURY_CLIENT: {
            "lifestyle": [LifestyleType.LUXURY, LifestyleType.ENTERTAINMENT],
            "privacy": PrivacyLevel.HIGH,
            "spatial_focus": ["Walk-in Wardrobe", "Home Theatre", "Premium Finishes"],
            "storage_need": "HIGH",
            "comfort_expectation": "PREMIUM"
        }
    }

    LIFESTYLE_PATTERNS = {
        LifestyleType.LUXURY: {
            "social_intensity": 0.9,
            "privacy_expectation": "HIGH",
            "material_preference": "PREMIUM"
        },
        LifestyleType.MINIMALIST: {
            "social_intensity": 0.4,
            "privacy_expectation": "MODERATE",
            "storage_need": "LOW"
        },
        LifestyleType.SOCIAL: {
            "social_intensity": 1.0,
            "gathering_frequency": "HIGH",
            "public_zone_size": "LARGE"
        },
        LifestyleType.PRIVATE: {
            "social_intensity": 0.2,
            "privacy_expectation": "MAXIMUM",
            "buffer_zones": True
        }
    }
