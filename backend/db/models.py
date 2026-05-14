from sqlalchemy import Column, Integer, String, DateTime, JSON
from .database import Base
import datetime
import uuid

class ValidationAudit(Base):
    __tablename__ = "validation_audits"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    project_name = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    inputs = Column(JSON) # Stores corridor_width, occupancy, jurisdiction, etc.
    result = Column(JSON) # Stores verdict, recommendation, etc.
    status = Column(String) # PASS/FAIL
