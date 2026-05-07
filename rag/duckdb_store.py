import duckdb
import config

class DuckDBStore:
    """Stores and retrieves document chunks using DuckDB."""
    
    def __init__(self, db_path: str = config.DUCKDB_PATH):
        self.db_path = db_path
        self.conn = duckdb.connect(db_path)
        self._initialize_db()
        
    def _initialize_db(self):
        """Creates the necessary tables if they don't exist."""
        # Using a list of floats for the embedding.
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS document_chunks (
                id INTEGER PRIMARY KEY,
                content TEXT,
                embedding DOUBLE[]
            )
        """)
        
        # Create sequence for auto-increment ID if it doesn't exist
        self.conn.execute("CREATE SEQUENCE IF NOT EXISTS chunk_id_seq")

    def insert_chunks(self, chunks: list[str], embeddings: list[list[float]]):
        """Inserts chunks and their corresponding embeddings into DuckDB."""
        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings lists must be of the same length.")
            
        for chunk, embedding in zip(chunks, embeddings):
            self.conn.execute("""
                INSERT INTO document_chunks (id, content, embedding)
                VALUES (nextval('chunk_id_seq'), ?, ?)
            """, (chunk, embedding))
            
    def search(self, query_embedding: list[float], top_k: int = 3) -> list[dict]:
        """
        Retrieves the top_k most similar chunks using cosine similarity.
        DuckDB v1.1.0 supports list_cosine_similarity or array_cosine_similarity.
        """
        # Using list_cosine_similarity function available in recent DuckDB versions
        # Or array_cosine_similarity depending on array type. We used DOUBLE[] (array).
        try:
            result = self.conn.execute(f"""
                SELECT 
                    content,
                    array_cosine_similarity(embedding, ?::DOUBLE[]) as similarity
                FROM document_chunks
                ORDER BY similarity DESC NULLS LAST
                LIMIT ?
            """, (query_embedding, top_k)).fetchall()
        except duckdb.BinderException:
            # Fallback if array_cosine_similarity is not found (depends on version/extensions)
            # Alternatively use list_cosine_distance
            result = self.conn.execute(f"""
                SELECT 
                    content,
                    list_cosine_similarity(embedding::DOUBLE[], ?::DOUBLE[]) as similarity
                FROM document_chunks
                ORDER BY similarity DESC NULLS LAST
                LIMIT ?
            """, (query_embedding, top_k)).fetchall()

        return [{"content": row[0], "score": row[1]} for row in result]
        
    def get_all_chunks(self) -> list[str]:
        result = self.conn.execute("SELECT content FROM document_chunks").fetchall()
        return [row[0] for row in result]
