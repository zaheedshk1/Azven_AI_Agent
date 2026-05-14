from typing import List, Dict, Any, Optional
from src.knowledge.memory.models.memory_model import MemoryModel
from src.knowledge.memory.storage.memory_store import MemoryStore
from src.knowledge.embedding.engine.retrieval_engine import RetrievalEngine
from src.knowledge.graph.engine.semantic_engine import SemanticEngine

class IntegrityValidator:
    """
    Validates the integrity of the knowledge memory system.
    Detects broken references, duplicates, and inconsistencies.
    """
    def __init__(self, 
                 memory_store: Optional[MemoryStore] = None,
                 retrieval_engine: Optional[RetrievalEngine] = None,
                 semantic_engine: Optional[SemanticEngine] = None):
        self.store = memory_store or MemoryStore()
        self.retrieval_engine = retrieval_engine or RetrievalEngine()
        self.semantic_engine = semantic_engine or SemanticEngine()

    def validate_all(self) -> Dict[str, Any]:
        """Runs all integrity checks."""
        entries = self.store.list_entries()
        results = {
            "total_entries": len(entries),
            "broken_embedding_refs": [],
            "broken_graph_refs": [],
            "duplicate_checksums": [],
            "missing_source_refs": [],
            "integrity_score": 100.0
        }

        checksums = {}
        
        for entry in entries:
            # 1. Check Embedding References
            for emb_ref in entry.embedding_refs:
                found = any(e.embedding_id == emb_ref for e in self.retrieval_engine.vector_store.embeddings)
                if not found:
                    results["broken_embedding_refs"].append({
                        "memory_id": entry.memory_id,
                        "broken_ref": emb_ref
                    })

            # 2. Check Graph References
            for graph_ref in entry.graph_refs:
                if graph_ref not in self.semantic_engine.nodes:
                    results["broken_graph_refs"].append({
                        "memory_id": entry.memory_id,
                        "broken_ref": graph_ref
                    })

            # 3. Check for Duplicate Checksums
            if entry.checksum in checksums:
                results["duplicate_checksums"].append({
                    "checksum": entry.checksum,
                    "ids": [checksums[entry.checksum], entry.memory_id]
                })
            else:
                checksums[entry.checksum] = entry.memory_id

            # 4. Check for missing metadata source info
            if not entry.metadata.get("rule_id") and not entry.metadata.get("node_id"):
                results["missing_source_refs"].append(entry.memory_id)

        # Calculate score
        total_errors = (
            len(results["broken_embedding_refs"]) + 
            len(results["broken_graph_refs"]) + 
            len(results["duplicate_checksums"]) + 
            len(results["missing_source_refs"])
        )
        
        if len(entries) > 0:
            results["integrity_score"] = max(0.0, 100.0 - (total_errors / len(entries) * 100))
        
        return results

    def cleanup_duplicates(self) -> int:
        """Removes entries with duplicate checksums, keeping the latest."""
        entries = self.store.list_entries()
        checksum_map = {}
        deleted_count = 0
        
        for entry in entries:
            if entry.checksum in checksum_map:
                existing = checksum_map[entry.checksum]
                if entry.updated_at > existing.updated_at:
                    self.store.delete_entry(existing.memory_id)
                    checksum_map[entry.checksum] = entry
                else:
                    self.store.delete_entry(entry.memory_id)
                deleted_count += 1
            else:
                checksum_map[entry.checksum] = entry
        
        return deleted_count
