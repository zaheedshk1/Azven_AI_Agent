import os
import uuid
from typing import List
from PIL import Image
from .base_parser import BaseParser
from ..models.ingestion_models import RawEntity, IngestionMetadata, FileType

try:
    import fitz
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

class VisualParser(BaseParser):
    """
    Parses Images and PDF floorplans using Computer Vision and OCR concepts.
    """
    def parse(self, file_path: str) -> List[RawEntity]:
        entities = []
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            if not PDF_AVAILABLE:
                print("Warning: PyMuPDF not installed. Returning empty entities.")
                return []
            
            try:
                doc = fitz.open(file_path)
                for i, page in enumerate(doc):
                    entities.append(RawEntity(
                        original_id=f"PDF_PAGE_{i+1}",
                        type="DOCUMENT_PAGE",
                        properties={
                            "page_index": i,
                            "text_count": len(page.get_text())
                        },
                        geometry_data={"width": page.rect.width, "height": page.rect.height}
                    ))
                    # Extract Text Blocks as symbolic labels
                    for block in page.get_text("blocks"):
                        entities.append(RawEntity(
                            original_id=f"BLOCK_{i}_{uuid.uuid4().hex[:6]}",
                            type="LABEL",
                            properties={"text": block[4]},
                            geometry_data={"bbox": block[:4]}
                        ))
                doc.close()
            except Exception as e:
                print(f"PDF Parsing Error: {e}")
        else:
            try:
                with Image.open(file_path) as img:
                    entities.append(RawEntity(
                        original_id="IMG_ROOT",
                        type="IMAGE_PLAN",
                        properties={
                            "mode": img.mode,
                            "format": img.format
                        },
                        geometry_data={
                            "width_px": img.width,
                            "height_px": img.height
                        }
                    ))
                    
                    # Symbolic Room Extraction (Simulation)
                    # In production, this would be an ML model output
                    # Here we simulate finding a "Main Room" if the image is large
                    if img.width > 500:
                        entities.append(RawEntity(
                            original_id="EXTRACTED_ROOM_001",
                            type="EXTRACTED_SPACE",
                            properties={"label_detected": "LIVING"},
                            geometry_data={"bbox": [50, 50, 400, 400], "confidence": 0.85}
                        ))
            except Exception as e:
                print(f"Image Parsing Error: {e}")
                
        return entities

    def get_metadata(self, file_path: str) -> IngestionMetadata:
        stat = os.stat(file_path)
        ext = os.path.splitext(file_path)[1].lower()
        file_type = FileType.PDF if ext == '.pdf' else FileType.IMAGE
        
        return IngestionMetadata(
            file_name=os.path.basename(file_path),
            file_type=file_type,
            file_size_bytes=stat.st_size,
            units="px" if file_type == FileType.IMAGE else "mm"
        )
