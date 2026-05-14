import sqlite3
import os
import json
from datetime import datetime
from config.settings import DB_PATH

def init_db():
    """Initialize the database and create the table if it doesn't exist."""
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Create the validation_history table as per Phase 14.1 requirements
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS validation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                request_id TEXT,
                project_name TEXT,
                corridor_width INTEGER,
                occupancy INTEGER,
                jurisdiction TEXT,
                verdict TEXT,
                recommendation TEXT,
                rules_applied TEXT, -- JSON string
                timestamp TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"CRITICAL: Database initialization failed: {e}")

def get_db_connection():
    """Returns a sqlite3 connection with Row factory."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def insert_validation_record(data: dict):
    """
    Inserts a validation record into the database.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Ensure rules_applied is a JSON string
        rules_applied = data.get("rules_applied", "[]")
        if not isinstance(rules_applied, str):
            rules_applied = json.dumps(rules_applied)
            
        cursor.execute('''
            INSERT INTO validation_history (
                request_id, project_name, corridor_width, occupancy, 
                jurisdiction, verdict, recommendation, rules_applied, timestamp
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get("request_id"),
            data.get("project_name"),
            data.get("corridor_width"),
            data.get("occupancy"),
            data.get("jurisdiction"),
            data.get("verdict"),
            data.get("recommendation"),
            rules_applied,
            data.get("timestamp", datetime.now().isoformat())
        ))
        
        conn.commit()
        conn.close()
    except Exception as e:
        from backend.logs.error_logger import log_error
        log_error(f"Database insert failed: {e}", error_type="DATABASE_ERROR")

def get_validation_history(project_name=None, verdict=None, jurisdiction=None):
    """
    Retrieves validation history from the database with optional filters.
    Returns newest first.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = "SELECT * FROM validation_history WHERE 1=1"
        params = []
        
        if project_name:
            query += " AND project_name = ?"
            params.append(project_name)
        
        if verdict:
            query += " AND verdict = ?"
            params.append(verdict)
            
        if jurisdiction:
            query += " AND jurisdiction = ?"
            params.append(jurisdiction)
            
        query += " ORDER BY id DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        records = []
        for row in rows:
            record = dict(row)
            try:
                record["rules_applied"] = json.loads(record["rules_applied"])
            except:
                record["rules_applied"] = []
            records.append(record)
            
        conn.close()
        return records
    except Exception as e:
        from backend.logs.error_logger import log_error
        log_error(f"Database query failed: {e}", error_type="DATABASE_ERROR")
        return []

def get_validation_by_request_id(request_id: str):
    """
    Retrieves a single validation record by request_id.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM validation_history WHERE request_id = ?", (request_id,))
        row = cursor.fetchone()
        
        if row:
            record = dict(row)
            try:
                record["rules_applied"] = json.loads(record["rules_applied"])
            except:
                record["rules_applied"] = []
            conn.close()
            return record
            
        conn.close()
        return None
    except Exception as e:
        from backend.logs.error_logger import log_error
        log_error(f"Database fetch failed for {request_id}: {e}", error_type="DATABASE_ERROR")
        return None
init_db()
