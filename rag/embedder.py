from sentence_transformers import SentenceTransformer
import config

class Embedder:
    """Generates embeddings for text chunks."""
    
    def __init__(self, model_name: str = config.EMBEDDING_MODEL_ID):
        self.model = SentenceTransformer(model_name)
        
    def embed_text(self, text: str) -> list[float]:
        """Generates an embedding for a single string."""
        embedding = self.model.encode(text)
        return embedding.tolist()
        
    def embed_chunks(self, chunks: list[str]) -> list[list[float]]:
        """Generates embeddings for a list of text chunks."""
        if not chunks:
            return []
        embeddings = self.model.encode(chunks)
        return [emb.tolist() for emb in embeddings]
