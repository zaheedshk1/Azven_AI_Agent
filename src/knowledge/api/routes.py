from fastapi import APIRouter, HTTPException
from typing import List, Optional
from src.knowledge.repository.knowledge_repository import knowledge_repo
from src.api.schemas import ApiResponse

router = APIRouter(prefix="/knowledge", tags=["Knowledge"])

@router.get("/rules", response_model=ApiResponse)
async def get_all_rules():
    """Retrieve all validation rules from the knowledge repository."""
    try:
        rules = knowledge_repo.get_all_rules()
        return {"success": True, "data": rules, "error": None}
    except Exception as e:
        return {"success": False, "data": None, "error": str(e)}

@router.get("/rules/{rule_id}", response_model=ApiResponse)
async def get_rule(rule_id: str):
    """Retrieve a single rule by its ID."""
    rule = knowledge_repo.get_rule_by_id(rule_id)
    if not rule:
        raise HTTPException(status_code=404, detail=f"Rule {rule_id} not found")
    return {"success": True, "data": rule, "error": None}

@router.get("/search", response_model=ApiResponse)
async def search_rules(q: str):
    """Search rules by keyword (title, description, or tags)."""
    try:
        results = knowledge_repo.search_by_keyword(q)
        return {"success": True, "data": results, "error": None}
    except Exception as e:
        return {"success": False, "data": None, "error": str(e)}

@router.get("/jurisdiction/{name}", response_model=ApiResponse)
async def get_rules_by_jurisdiction(name: str):
    """Retrieve all rules for a specific jurisdiction."""
    try:
        results = knowledge_repo.search_by_jurisdiction(name)
        return {"success": True, "data": results, "error": None}
    except Exception as e:
        return {"success": False, "data": None, "error": str(e)}
