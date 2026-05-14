from typing import Dict, List, Optional
from ..models.material_models import MaterialDefinition, MaterialProperties

class MaterialLibrary:
    """
    Symbolic material library for interior design intelligence.
    """
    
    def __init__(self):
        self.materials: Dict[str, MaterialDefinition] = self._initialize_library()

    def _initialize_library(self) -> Dict[str, MaterialDefinition]:
        lib = {}

        # FLOORING
        lib["marble_italian"] = MaterialDefinition(
            material_id="marble_italian",
            name="Italian Marble",
            category="FLOORING",
            properties=MaterialProperties(durability=8, maintenance=4, cost_index=10, texture="Smooth/Polished", reflectivity=0.8),
            compatible_styles=["LUXURY", "TRADITIONAL", "CONTEMPORARY"],
            tags=["premium", "natural", "luxury"]
        )
        lib["vitrified_tiles"] = MaterialDefinition(
            material_id="vitrified_tiles",
            name="Vitrified Tiles",
            category="FLOORING",
            properties=MaterialProperties(durability=9, maintenance=9, cost_index=5, texture="Smooth", reflectivity=0.6),
            compatible_styles=["MODERN", "CONTEMPORARY", "MINIMALIST"],
            tags=["durable", "affordable"]
        )
        lib["hardwood_oak"] = MaterialDefinition(
            material_id="hardwood_oak",
            name="Oak Hardwood",
            category="FLOORING",
            properties=MaterialProperties(durability=7, maintenance=5, cost_index=8, texture="Grainy", reflectivity=0.2),
            compatible_styles=["SCANDINAVIAN", "MODERN", "MID_CENTURY_MODERN"],
            tags=["warm", "natural", "timeless"]
        )
        lib["polished_concrete"] = MaterialDefinition(
            material_id="polished_concrete",
            name="Polished Concrete",
            category="FLOORING",
            properties=MaterialProperties(durability=10, maintenance=8, cost_index=6, texture="Smooth/Industrial", reflectivity=0.4),
            compatible_styles=["INDUSTRIAL", "MINIMALIST"],
            tags=["raw", "urban", "modern"]
        )

        # WALL FINISH
        lib["texture_paint_silk"] = MaterialDefinition(
            material_id="texture_paint_silk",
            name="Silk Texture Paint",
            category="WALL_FINISH",
            properties=MaterialProperties(durability=6, maintenance=7, cost_index=4, texture="Silky", reflectivity=0.3),
            compatible_styles=["CONTEMPORARY", "MODERN", "LUXURY"],
            tags=["versatile", "elegant"]
        )
        lib["veneer_walnut"] = MaterialDefinition(
            material_id="veneer_walnut",
            name="Walnut Veneer",
            category="WALL_FINISH",
            properties=MaterialProperties(durability=7, maintenance=6, cost_index=9, texture="Wood Grain", reflectivity=0.1),
            compatible_styles=["LUXURY", "TRADITIONAL", "MID_CENTURY_MODERN"],
            tags=["warm", "premium", "sophisticated"]
        )
        lib["brick_cladding"] = MaterialDefinition(
            material_id="brick_cladding",
            name="Exposed Brick Cladding",
            category="WALL_FINISH",
            properties=MaterialProperties(durability=9, maintenance=8, cost_index=6, texture="Rough", reflectivity=0.05),
            compatible_styles=["INDUSTRIAL", "BOHEMIAN"],
            tags=["raw", "textured", "rustic"]
        )
        lib["wallpaper_damask"] = MaterialDefinition(
            material_id="wallpaper_damask",
            name="Damask Wallpaper",
            category="WALL_FINISH",
            properties=MaterialProperties(durability=5, maintenance=4, cost_index=7, texture="Patterned", reflectivity=0.1),
            compatible_styles=["TRADITIONAL", "LUXURY"],
            tags=["decorative", "formal"]
        )

        # CEILING
        lib["gypsum_board"] = MaterialDefinition(
            material_id="gypsum_board",
            name="Gypsum Board",
            category="CEILING",
            properties=MaterialProperties(durability=7, maintenance=8, cost_index=4, texture="Smooth", reflectivity=0.1),
            compatible_styles=["MODERN", "CONTEMPORARY", "MINIMALIST", "LUXURY"],
            tags=["versatile", "standard"]
        )
        lib["wooden_rafters"] = MaterialDefinition(
            material_id="wooden_rafters",
            name="Wooden Rafters",
            category="CEILING",
            properties=MaterialProperties(durability=8, maintenance=6, cost_index=8, texture="Wood Grain", reflectivity=0.1),
            compatible_styles=["SCANDINAVIAN", "INDUSTRIAL", "LUXURY"],
            tags=["architectural", "warm"]
        )

        return lib

    def get_material(self, material_id: str) -> Optional[MaterialDefinition]:
        return self.materials.get(material_id)

    def filter_by_category(self, category: str) -> List[MaterialDefinition]:
        return [m for m in self.materials.values() if m.category == category]

    def filter_by_style(self, style_name: str) -> List[MaterialDefinition]:
        return [m for m in self.materials.values() if style_name in m.compatible_styles]
