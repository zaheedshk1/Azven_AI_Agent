import hashlib
import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime
from src.knowledge.memory.models.memory_model import MemoryModel
from src.knowledge.memory.storage.memory_store import MemoryStore
from src.knowledge.embedding.engine.retrieval_engine import RetrievalEngine
from src.knowledge.graph.engine.semantic_engine import SemanticEngine
from src.knowledge.repository.knowledge_repository import knowledge_repo

class MemoryEngine:
    """
    Core engine for managing architectural knowledge consolidation and persistence.
    """
    def __init__(self, 
                 memory_store: Optional[MemoryStore] = None,
                 retrieval_engine: Optional[RetrievalEngine] = None,
                 semantic_engine: Optional[SemanticEngine] = None):
        self.store = memory_store or MemoryStore()
        self.retrieval_engine = retrieval_engine or RetrievalEngine()
        self.semantic_engine = semantic_engine or SemanticEngine()

    def consolidate_knowledge(self) -> Dict[str, int]:
        """
        Consolidates knowledge from all sources (Repository, Graph, Embeddings)
        into the persistent memory store.
        """
        stats = {
            "rules_processed": 0,
            "graph_nodes_processed": 0,
            "new_entries": 0,
            "updated_entries": 0,
            "duplicates_detected": 0
        }

        # 1. Process Rules from Repository
        rules = knowledge_repo.get_all_rules()
        for rule in rules:
            stats["rules_processed"] += 1
            checksum = self._calculate_checksum(rule.dict())
            
            # Check for existing entry by source ID or checksum
            existing_entry = self._find_entry_by_source_id(rule.rule_id)
            
            if existing_entry:
                if existing_entry.checksum != checksum:
                    # Update existing
                    existing_entry.version = self._increment_version(existing_entry.version)
                    existing_entry.checksum = checksum
                    existing_entry.updated_at = datetime.utcnow()
                    existing_entry.metadata.update({"rule_data": rule.dict()})
                    self.store.add_entry(existing_entry)
                    stats["updated_entries"] += 1
                else:
                    stats["duplicates_detected"] += 1
            else:
                # Create new entry
                new_entry = MemoryModel(
                    knowledge_type="RULE",
                    source=rule.source,
                    version="1.0.0",
                    checksum=checksum,
                    metadata={"rule_id": rule.rule_id, "rule_data": rule.dict()}
                )
                # Link embeddings
                new_entry.embedding_refs = self._find_embedding_refs(rule.rule_id)
                # Link graph
                new_entry.graph_refs = [rule.rule_id] if self.semantic_engine.get_node(rule.rule_id) else []
                
                self.store.add_entry(new_entry)
                stats["new_entries"] += 1

        # 2. Process Graph Nodes
        nodes = self.semantic_engine.nodes
        for node_id, node in nodes.items():
            stats["graph_nodes_processed"] += 1
            # Skip if already processed as a rule (assuming same IDs often used)
            if self._find_entry_by_source_id(node_id):
                continue

            checksum = self._calculate_checksum(node.dict())
            existing_entry = self.store.get_by_checksum(checksum)

            if not existing_entry:
                new_entry = MemoryModel(
                    knowledge_type="CONCEPT",
                    source="semantic_graph",
                    version="1.0.0",
                    checksum=checksum,
                    metadata={"node_id": node_id, "node_data": node.dict()}
                )
                new_entry.embedding_refs = self._find_embedding_refs(node_id)
                new_entry.graph_refs = [node_id]
                self.store.add_entry(new_entry)
                stats["new_entries"] += 1
            else:
                stats["duplicates_detected"] += 1

        return stats

    def sync_memory(self):
        """
        Synchronizes memory with external layers (re-indexing if needed).
        """
        # Ensure retrieval engine is indexed
        self.retrieval_engine.index_all()
        # Consolidate into memory store
        return self.consolidate_knowledge()

    def get_status(self) -> Dict[str, Any]:
        """Returns health and stats of the memory system."""
        entries = self.store.list_entries()
        return {
            "total_entries": len(entries),
            "by_type": {
                "RULE": len([e for e in entries if e.knowledge_type == "RULE"]),
                "CONCEPT": len([e for e in entries if e.knowledge_type == "CONCEPT"])
            },
            "last_updated": max([e.updated_at for e in entries]) if entries else None,
            "storage_path": self.store.storage_path
        }

    def _calculate_checksum(self, data: Dict[str, Any]) -> str:
        """Generates a stable checksum for data."""
        serialized = json.dumps(data, sort_keys=True, default=str).encode('utf-8')
        return hashlib.sha256(serialized).hexdigest()

    def _find_entry_by_source_id(self, source_id: str) -> Optional[MemoryModel]:
        """Finds a memory entry by its underlying source ID (rule_id or node_id)."""
        for entry in self.store.list_entries():
            if entry.metadata.get("rule_id") == source_id or entry.metadata.get("node_id") == source_id:
                return entry
        return None

    def _find_embedding_refs(self, source_id: str) -> List[str]:
        """Finds IDs of related embeddings."""
        return [
            e.embedding_id for e in self.retrieval_engine.vector_store.embeddings 
            if e.rule_id == source_id
        ]

    def _increment_version(self, version: str) -> str:
        """Simple semantic versioning increment."""
        parts = version.split('.')
        if len(parts) == 3:
            parts[2] = str(int(parts[2]) + 1)
            return ".".join(parts)
        return version + ".1"

import json # needed for _calculate_checksum
