from typing import List, Dict

class Chunker:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 100):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """Splits document text into chunks."""
        all_chunks = []
        for doc in documents:
            text = doc["text"]
            source = doc["source"]
            
            # Simple chunking logic
            start = 0
            while start < len(text):
                end = start + self.chunk_size
                chunk_text = text[start:end]
                
                # Try to find the last newline or space to avoid cutting words/sentences
                if end < len(text):
                    last_space = chunk_text.rfind(' ')
                    if last_space != -1:
                        chunk_text = chunk_text[:last_space]
                        end = start + last_space

                all_chunks.append({
                    "text": chunk_text.strip(),
                    "source": source,
                    "start_index": start
                })
                
                start = end - self.chunk_overlap
                if start >= len(text) or end >= len(text):
                    break
        
        return all_chunks
