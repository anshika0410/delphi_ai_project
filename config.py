import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
DUCKDB_PATH = os.getenv("DUCKDB_PATH", "rag_storage.duckdb")
MODEL_ID = "google/gemini-2.5-flash:free"
EMBEDDING_MODEL_ID = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Ensure that the API key is set
if not OPENROUTER_API_KEY:
    print("Warning: OPENROUTER_API_KEY is not set in the environment.")
