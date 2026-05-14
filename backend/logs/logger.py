import json
import os
import datetime
from typing import Any, Dict
from config.settings import VALIDATION_LOG_FILE, ERROR_LOG_FILE

def _write_to_log(file_path: str, record: Dict[str, Any]):
    """Helper to write a record to a JSON list file safely."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        logs = []
        if os.path.exists(file_path):
            try:
                with open(file_path, "r") as f:
                    content = f.read().strip()
                    if content:
                        logs = json.loads(content)
                    if not isinstance(logs, list):
                        logs = []
            except (json.JSONDecodeError, IOError):
                # Fallback for corrupted file
                logs = []
                
        logs.append(record)
        
        with open(file_path, "w") as f:
            json.dump(logs, f, indent=2)
    except Exception as e:
        # Avoid crashing the system if logging fails
        print(f"CRITICAL: Logging error in {file_path}: {e}")

def log_validation(data: Dict[str, Any]):
    """Appends a validation record to the JSON log file."""
    timestamp = datetime.datetime.now().isoformat()
    record = {
        "timestamp": timestamp,
        **data
    }
    _write_to_log(VALIDATION_LOG_FILE, record)

def log_error_legacy(data: Dict[str, Any]):
    """Deprecated: Appends an error record to the JSON log file using legacy format."""
    timestamp = datetime.datetime.now().isoformat()
    record = {
        "timestamp": timestamp,
        **data
    }
    _write_to_log(ERROR_LOG_FILE, record)
