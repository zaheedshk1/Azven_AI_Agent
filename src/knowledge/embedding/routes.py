from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional, Dict, Any
from src.knowledge.embedding.engine.retrieval_engine import RetrievalEngine

router = APIRouter(prefix="/embedding", tags=["Semantic Retrieval"])
engine = RetrievalEngine()

@router.post("/index")
async def reindex_all():
    """Re-indexes all knowledge sources into the vector store."""
    try:
        count = engine.index_all()
        return {"status": "success", "indexed_count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Indexing failed: {str(e)}")

@router.get("/search")
async def semantic_search(q: str = Query(..., description="Semantic search query"), top_k: int = 5):
    """Performs semantic search across all knowledge sources."""
    try:
        results = engine.semantic_search(q, top_k=top_k)
        return {"query": q, "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

@router.get("/similar/{rule_id}")
async def get_similar(rule_id: str, top_k: int = 3):
    """Finds rules or concepts similar to a specific rule ID."""
    results = engine.get_similar_rules(rule_id, top_k=top_k)
    if not results and rule_id not in [e.rule_id for e in engine.vector_store.embeddings]:
        raise HTTPException(status_code=404, detail=f"Rule ID {rule_id} not found in vector store. Please index first.")
    return {"rule_id": rule_id, "similar": results}

@router.get("/status")
async def get_status():
    """Returns the status of the embedding and vector store."""
    return {
        "indexed_items": len(engine.vector_store.embeddings),
        "model_info": engine.embedding_engine.get_model_info(),
        "storage_path": engine.vector_store.storage_path
    }
