from typing import List, Dict, Any
from ..models.ingestion_models import RawEntity, IngestionMetadata, FileType
from src.bim.ifc.models.ifc_models import IFCProject, IFCEntity, IFCRelationship

class SymbolicConverter:
    """
    Converts raw extracted entities into normalized symbolic building graphs.
    """
    def convert(self, 
                raw_entities: List[RawEntity], 
                metadata: IngestionMetadata) -> IFCProject:
        
        entities = []
        relationships = []
        traces = []
        
        # Determine normalization factor (e.g., px to mm)
        factor = 1.0
        if metadata.units == "px":
            factor = 25.4 / 96.0 # Assume 96 DPI for initial estimate
            traces.append(f"Applied pixel-to-mm normalization factor: {factor:.4f}")

        for raw in raw_entities:
            # Type Mapping Intelligence
            ifc_type, normalized_props = self._map_to_ifc(raw, metadata)
            
            # Coordinate Normalization
            normalized_loc = self._normalize_geometry(raw.geometry_data, factor)
            
            entity = IFCEntity(
                global_id=f"SYMB_{raw.original_id}",
                ifc_type=ifc_type,
                name=raw.properties.get("text") or raw.properties.get("name") or raw.original_id,
                properties=normalized_props,
                location=normalized_loc
            )
            entities.append(entity)
            traces.append(f"Converted {raw.type} ({raw.original_id}) to {ifc_type}")

        # Basic spatial relationship detection (Symbolic)
        # e.g., if a LABEL is inside a BOUNDARY, it's a room name
        # (This will be expanded in Phase 22)
        
        return IFCProject(
            project_id=f"INGEST_{metadata.file_name}",
            site_name="Extracted Site",
            levels=["Level 0"],
            entities=entities,
            relationships=relationships
        ), traces

    def _map_to_ifc(self, raw: RawEntity, metadata: IngestionMetadata) -> (str, Dict[str, Any]):
        """Maps raw source types to IFC standard types."""
        raw_type = raw.type.upper()
        layer = (raw.source_layer or "").upper()
        
        # Layer-based inference (Common in DXF/PDF)
        if "WALL" in layer:
            return "IfcWall", {"source": "layer_inference", **raw.properties}
        if "DOOR" in layer or raw_type == "DOOR":
            return "IfcDoor", {"source": "layer_inference", **raw.properties}
        if "ROOM" in layer or "SPACE" in layer or raw_type == "EXTRACTED_SPACE":
            return "IfcSpace", {"source": "spatial_extraction", **raw.properties}
        
        # Default mapping
        return f"Ifc{raw.type.capitalize()}", raw.properties

    def _normalize_geometry(self, geometry_data: Dict[str, Any], factor: float) -> Dict[str, float]:
        """Normalizes various geometry formats to simple symbolic coordinates."""
        # Check for different geometry signatures
        if "insert" in geometry_data: # DXF Text
            ins = geometry_data["insert"]
            return {"x": ins[0] * factor, "y": ins[1] * factor, "z": ins[2] * factor}
        if "start" in geometry_data: # DXF Line
            start = geometry_data["start"]
            return {"x": start[0] * factor, "y": start[1] * factor, "z": start[2] * factor}
        if "bbox" in geometry_data: # Image bbox [x1, y1, x2, y2]
            bbox = geometry_data["bbox"]
            return {"x": bbox[0] * factor, "y": bbox[1] * factor}
            
        return {"x": 0.0, "y": 0.0}
