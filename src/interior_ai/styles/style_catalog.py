from typing import Dict, List
from ..ontology.style_types import InteriorStyle
from ..models.style_models import StyleDefinition, StyleCharacteristic

class StyleCatalog:
    """
    Symbolic style catalog containing design language for various interior styles.
    """
    
    def __init__(self):
        self.styles: Dict[InteriorStyle, StyleDefinition] = self._initialize_catalog()

    def _initialize_catalog(self) -> Dict[InteriorStyle, StyleDefinition]:
        catalog = {}

        # Modern Luxury
        catalog[InteriorStyle.LUXURY] = StyleDefinition(
            style=InteriorStyle.LUXURY,
            name="Modern Luxury",
            description="A blend of contemporary design with premium materials and sophisticated finishes.",
            key_characteristics=[
                StyleCharacteristic(name="Opulence", description="High-end materials and finishes", impact_weight=1.0),
                StyleCharacteristic(name="Layered Lighting", description="Multiple levels of ambient, task, and accent lighting", impact_weight=0.9),
                StyleCharacteristic(name="Symmetry", description="Balanced and harmonious layouts", impact_weight=0.8)
            ],
            primary_palette=["#FFFFFF", "#F5F5F5", "#D4AF37"], # White, Off-white, Gold
            accent_palette=["#1A1A1A", "#4A4A4A", "#C0C0C0"], # Black, Grey, Silver
            preferred_materials=["Marble", "Veneer", "Brass", "Velvet"],
            lighting_preference="Warm Indirect + Statement Chandeliers",
            furniture_language="Sleek, bespoke, metallic accents",
            luxury_score=1.0
        )

        # Minimalist
        catalog[InteriorStyle.MINIMALIST] = StyleDefinition(
            style=InteriorStyle.MINIMALIST,
            name="Minimalist",
            description="Focus on essential elements, clean lines, and a 'less is more' philosophy.",
            key_characteristics=[
                StyleCharacteristic(name="Simplicity", description="Uncluttered spaces and simple forms", impact_weight=1.0),
                StyleCharacteristic(name="Functionality", description="Every piece has a purpose", impact_weight=0.9),
                StyleCharacteristic(name="Open Space", description="Maximizing floor area and visual breathing room", impact_weight=0.8)
            ],
            primary_palette=["#FFFFFF", "#E0E0E0", "#BDBDBD"], # White, Light Grey
            accent_palette=["#212121", "#757575"], # Charcoal, Medium Grey
            preferred_materials=["Polished Concrete", "Natural Wood", "Glass", "Steel"],
            lighting_preference="Clean, recessed, natural light focused",
            furniture_language="Low profile, geometric, handle-less",
            luxury_score=0.6
        )

        # Scandinavian
        catalog[InteriorStyle.SCANDINAVIAN] = StyleDefinition(
            style=InteriorStyle.SCANDINAVIAN,
            name="Scandinavian",
            description="Nordic style focused on cozy functionality, natural light, and light wood tones.",
            key_characteristics=[
                StyleCharacteristic(name="Hygge", description="Cozy and comfortable ambiance", impact_weight=1.0),
                StyleCharacteristic(name="Natural Elements", description="Light wood and natural textiles", impact_weight=0.9),
                StyleCharacteristic(name="Practicality", description="Smart storage and functional layouts", impact_weight=0.8)
            ],
            primary_palette=["#FFFFFF", "#F0F0F0", "#D9E2EC"], # White, Light Grey, Pale Blue
            accent_palette=["#627D98", "#F2994A"], # Slate Blue, Warm Wood
            preferred_materials=["Light Oak", "Wool", "Linen", "Cotton"],
            lighting_preference="Soft, warm, multiple floor/table lamps",
            furniture_language="Tapered legs, organic shapes, light wood",
            luxury_score=0.5
        )

        # Industrial
        catalog[InteriorStyle.INDUSTRIAL] = StyleDefinition(
            style=InteriorStyle.INDUSTRIAL,
            name="Industrial",
            description="Raw, urban aesthetic featuring exposed structures and rugged materials.",
            key_characteristics=[
                StyleCharacteristic(name="Exposed Structures", description="Beams, pipes, and brickwork shown", impact_weight=1.0),
                StyleCharacteristic(name="Rugged Finishes", description="Raw wood and aged metal", impact_weight=0.9),
                StyleCharacteristic(name="Vintage Elements", description="Repurposed or factory-inspired decor", impact_weight=0.7)
            ],
            primary_palette=["#4E4E4E", "#2C2C2C", "#A0522D"], # Grey, Dark Grey, Sienna (Brick)
            accent_palette=["#B8860B", "#808080"], # Brass/Copper, Steel Grey
            preferred_materials=["Brick", "Concrete", "Iron", "Reclaimed Wood"],
            lighting_preference="Edison bulbs, track lighting, metal pendants",
            furniture_language="Sturdy, distressed, metal-framed",
            luxury_score=0.4
        )

        # Contemporary
        catalog[InteriorStyle.CONTEMPORARY] = StyleDefinition(
            style=InteriorStyle.CONTEMPORARY,
            name="Contemporary",
            description="Ever-evolving style that reflects current trends with a focus on form and line.",
            key_characteristics=[
                StyleCharacteristic(name="Bold Form", description="Strong visible lines and geometric shapes", impact_weight=1.0),
                StyleCharacteristic(name="Neutral Backdrop", description="Pop of color on a neutral base", impact_weight=0.8),
                StyleCharacteristic(name="Structural Clarity", description="Honest use of materials and structure", impact_weight=0.7)
            ],
            primary_palette=["#F7F7F7", "#EBEBEB", "#D1D1D1"],
            accent_palette=["#FF5733", "#33FF57", "#3357FF"], # Trendy accents
            preferred_materials=["Chrome", "Glass", "Laminate", "Engineered Stone"],
            lighting_preference="Geometric fixtures, cove lighting",
            furniture_language="Square edges, upholstered, metallic legs",
            luxury_score=0.7
        )

        # Neo-Classical (using TRADITIONAL as base or separate)
        catalog[InteriorStyle.TRADITIONAL] = StyleDefinition(
            style=InteriorStyle.TRADITIONAL,
            name="Neo Classical",
            description="Modern take on classical elegance with refined details and structured balance.",
            key_characteristics=[
                StyleCharacteristic(name="Ornate Details", description="Moldings, cornices, and decorative panels", impact_weight=1.0),
                StyleCharacteristic(name="Grandeur", description="Tall ceilings and large scale furniture", impact_weight=0.9),
                StyleCharacteristic(name="Formal Balance", description="Strict symmetry and axial arrangements", impact_weight=0.8)
            ],
            primary_palette=["#FFFDD0", "#E1D9D1", "#F5F5DC"], # Cream, Greige, Beige
            accent_palette=["#800000", "#000080", "#DAA520"], # Maroon, Navy, Gold
            preferred_materials=["Polished Marble", "Walnut Wood", "Silk", "Crystal"],
            lighting_preference="Large chandeliers, wall sconces, indirect cove",
            furniture_language="Curved lines, tufted upholstery, dark wood",
            luxury_score=0.95
        )

        return catalog

    def get_style(self, style_type: InteriorStyle) -> StyleDefinition:
        return self.styles.get(style_type)

    def list_styles(self) -> List[InteriorStyle]:
        return list(self.styles.keys())
