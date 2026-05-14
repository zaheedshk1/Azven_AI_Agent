import os
from typing import List
from .base_parser import BaseParser
from ..models.ingestion_models import RawEntity, IngestionMetadata, FileType

try:
    import ifcopenshell
    IFC_AVAILABLE = True
except ImportError:
    IFC_AVAILABLE = False

class IFCParser(BaseParser):
    """
    Parses IFC files to extract building entities and spatial relationships.
    """
    def parse(self, file_path: str) -> List[RawEntity]:
        if not IFC_AVAILABLE:
            print("Warning: ifcopenshell not installed. Returning empty entities.")
            return []

        try:
            model = ifcopenshell.open(file_path)
            entities = []
            
            # Extract basic building elements
            for element in model.by_type("IfcElement"):
                props = {}
                # Extract psets
                for definition in getattr(element, 'IsDefinedBy', []):
                    if definition.is_a('IfcRelDefinesByProperties'):
                        property_set = definition.RelatingPropertyDefinition
                        if property_set.is_a('IfcPropertySet'):
                            for prop in property_set.HasProperties:
                                if prop.is_a('IfcPropertySingleValue'):
                                    props[prop.Name] = prop.NominalValue.wrappedValue if prop.NominalValue else None

                entities.append(RawEntity(
                    original_id=element.GlobalId,
                    type=element.is_a(),
                    properties=props,
                    geometry_data={
                        "placement": str(element.ObjectPlacement) if element.ObjectPlacement else None,
                        "representation": str(element.Representation) if element.Representation else None
                    }
                ))
            return entities
        except Exception as e:
            print(f"IFC Parsing Error: {e}")
            return []

    def get_metadata(self, file_path: str) -> IngestionMetadata:
        stat = os.stat(file_path)
        schema = "Unknown"
        if IFC_AVAILABLE:
            try:
                model = ifcopenshell.open(file_path)
                schema = model.schema
            except:
                pass
                
        return IngestionMetadata(
            file_name=os.path.basename(file_path),
            file_type=FileType.IFC,
            file_size_bytes=stat.st_size,
            coordinate_system=schema
        )
