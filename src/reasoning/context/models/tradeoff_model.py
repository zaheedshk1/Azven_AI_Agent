from pydantic import BaseModel, Field
from typing import List, Dict, Any

class TradeoffItem(BaseModel):
    benefit: str
    penalty: str
    score: float # -1.0 to 1.0 (positive is net benefit)
    category: str

class TradeoffModel(BaseModel):
    tradeoffs: List[TradeoffItem] = Field(default_factory=list)
    overall_recommendation: str
    net_score: float
