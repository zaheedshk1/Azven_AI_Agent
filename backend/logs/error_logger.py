import json
import os
import datetime
import traceback
from typing import Any, Dict, Optional
from fastapi.responses import JSONResponse
from config.settings import ERROR_LOG_FILE

def log_error(
    message: str,
    error_type: str = "GENERIC_ERROR",
    endpoint: str = "N/A",
    request_id: str = "N/A",
    exception: Optional[Exception] = None
):
    """
    Centralized error logger for capturing structured error data.
    """
    try:
        os.makedirs(os.path.dirname(ERROR_LOG_FILE), exist_ok=True)
        
        stack_trace = "N/A"
        if exception:
            stack_trace = "".join(traceback.format_exception(type(exception), exception, exception.__traceback__))
        
        error_record = {
            "timestamp": datetime.datetime.now().isoformat(),
            "error_type": error_type,
            "message": message,
            "endpoint": endpoint,
            "request_id": request_id,
            "stack_trace": stack_trace
        }
        
        logs = []
        if os.path.exists(ERROR_LOG_FILE):
            try:
                with open(ERROR_LOG_FILE, "r") as f:
                    content = f.read().strip()
                    if content:
                        logs = json.loads(content)
                    if not isinstance(logs, list):
                        logs = []
            except (json.JSONDecodeError, IOError):
                logs = []
                
        logs.append(error_record)
        
        with open(ERROR_LOG_FILE, "w") as f:
            json.dump(logs, f, indent=2)
    except Exception as e:
        print(f"CRITICAL: Failed to write to error log: {e}")

def safe_error_response(
    message: str, 
    request_id: str = "N/A", 
    status_code: int = 500
) -> JSONResponse:
    """
    Returns a safe JSON response for API failures.
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "data": None,
            "error": {
                "message": message,
                "request_id": request_id
            }
        }
    )
