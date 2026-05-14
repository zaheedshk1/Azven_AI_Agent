import os
from pypdf import PdfReader
from typing import List, Dict

class DocumentLoader:
    def __init__(self, directory: str):
        self.directory = directory

    def load_documents(self) -> List[Dict[str, str]]:
        """Loads all PDFs from the directory and extracts text."""
        documents = []
        if not os.path.exists(self.directory):
            os.makedirs(self.directory)
            return documents

        for filename in os.listdir(self.directory):
            if filename.endswith(".pdf"):
                path = os.path.join(self.directory, filename)
                text = self._extract_text_from_pdf(path)
                if text:
                    documents.append({
                        "text": text,
                        "source": filename,
                        "path": path
                    })
            elif filename.endswith(".txt"):
                path = os.path.join(self.directory, filename)
                with open(path, "r", encoding="utf-8") as f:
                    documents.append({
                        "text": f.read(),
                        "source": filename,
                        "path": path
                    })
        return documents

    def _extract_text_from_pdf(self, file_path: str) -> str:
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
            return ""
