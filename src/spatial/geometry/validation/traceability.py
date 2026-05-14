import logging
from typing import Any, Dict, List

class GeometryTraceabilitySystem:
    """
    Audit log for all geometric operations.
    Ensures that every change to the geometry is traceable.
    """
    def __init__(self):
        self.logs = []
        self.logger = logging.getLogger("geometry_traceability")

    def log_operation(self, operation: str, input_data: Any, output_data: Any, metadata: Dict[str, Any] = None):
        entry = {
            "operation": operation,
            "input_size": len(input_data) if hasattr(input_data, "__len__") else 1,
            "output_size": len(output_data) if hasattr(output_data, "__len__") else 1,
            "metadata": metadata or {}
        }
        self.logs.append(entry)
        self.logger.info(f"Geometry Operation: {operation} | Input Size: {entry['input_size']} | Output Size: {entry['output_size']}")

    def get_history(self) -> List[Dict[str, Any]]:
        return self.logs
