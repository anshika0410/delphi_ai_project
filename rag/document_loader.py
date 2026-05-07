import os
from pypdf import PdfReader

class DocumentLoader:
    """Loads documents from the filesystem."""
    
    @staticmethod
    def load_document(file_path: str) -> str:
        """Loads a document and returns its text content."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Document not found: {file_path}")
            
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.pdf':
            return DocumentLoader._load_pdf(file_path)
        elif ext in ['.txt', '.md']:
            return DocumentLoader._load_text(file_path)
        else:
            raise ValueError(f"Unsupported file type: {ext}")
            
    @staticmethod
    def _load_pdf(file_path: str) -> str:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text
        
    @staticmethod
    def _load_text(file_path: str) -> str:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
