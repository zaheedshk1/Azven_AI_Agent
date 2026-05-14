import os
import ezdxf
from typing import List
from .base_parser import BaseParser
from ..models.ingestion_models import RawEntity, IngestionMetadata, FileType

class DXFParser(BaseParser):
    """
    Parses DXF files using ezdxf to extract layers, lines, and blocks.
    """
    def parse(self, file_path: str) -> List[RawEntity]:
        try:
            doc = ezdxf.readfile(file_path)
            msp = doc.modelspace()
            entities = []
            
            # Extract Lines (Walls/Windows/Doors usually represented as lines/polylines)
            for entity in msp.query('LINE LWPOLYPOLYLINE'):
                entities.append(RawEntity(
                    original_id=entity.dxf.handle,
                    type=entity.dxftype(),
                    source_layer=entity.dxf.layer,
                    properties={
                        "color": entity.dxf.color,
                        "linetype": entity.dxf.linetype
                    },
                    geometry_data={
                        "start": getattr(entity.dxf, 'start', None),
                        "end": getattr(entity.dxf, 'end', None),
                        "points": [p for p in getattr(entity, 'points', [])] if hasattr(entity, 'points') else []
                    }
                ))
                
            # Extract Text/Labels (Room names, dimensions)
            for text in msp.query('TEXT MTEXT'):
                entities.append(RawEntity(
                    original_id=text.dxf.handle,
                    type="LABEL",
                    source_layer=text.dxf.layer,
                    properties={
                        "text": text.dxf.text if hasattr(text.dxf, 'text') else ""
                    },
                    geometry_data={
                        "insert": text.dxf.insert
                    }
                ))
                
            return entities
        except Exception as e:
            print(f"DXF Parsing Error: {e}")
            return []

    def get_metadata(self, file_path: str) -> IngestionMetadata:
        stat = os.stat(file_path)
        try:
            doc = ezdxf.readfile(file_path)
            header = doc.header
            units = header.get('$INSUNITS', 0)
            # Map DXF units to string
            unit_map = {0: "Unspecified", 1: "Inches", 4: "mm", 6: "Meters"}
            
            return IngestionMetadata(
                file_name=os.path.basename(file_path),
                file_type=FileType.DXF,
                file_size_bytes=stat.st_size,
                units=unit_map.get(units, "mm")
            )
        except:
            return IngestionMetadata(
                file_name=os.path.basename(file_path),
                file_type=FileType.DXF,
                file_size_bytes=stat.st_size
            )
