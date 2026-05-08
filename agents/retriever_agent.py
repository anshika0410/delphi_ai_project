from agno.agent import Agent
from agno.tools import Toolkit
from agno.models.openai import OpenAIChat
from rag.duckdb_store import DuckDBStore
from rag.embedder import Embedder
import config
import json

class RAGSearchTool(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="RAGSearch")
        self.store = DuckDBStore()
        self.embedder = Embedder()
        # Toolkit uses tools list or register
        self.register(self.search_documents)
        
    def search_documents(self, query: str) -> str:
        """
        Searches the local knowledge base for relevant document chunks based on the query.
        
        Args:
            query: The question or topic to search for in the documents.
        """
        query_embedding = self.embedder.embed_text(query)
        results = self.store.search(query_embedding, top_k=3)
        return json.dumps(results)

def get_retriever_agent() -> Agent:
    """Returns an agent specialized in searching documents and synthesizing answers."""
    model = OpenAIChat(
        id=config.MODEL_ID,
        api_key=config.OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1"
    )
    
    agent = Agent(
        name="RetrieverAgent",
        model=model,
        tools=[RAGSearchTool()],
        description="You are a research assistant. Use the RAGSearch tool to find relevant information from documents to answer user queries.",
        instructions=[
            "When asked a question about the documents, always use the RAGSearch tool to find relevant context.",
            "Synthesize the retrieved context to provide a clear and accurate answer.",
            "If the information is not in the documents, state that clearly."
        ],
        markdown=True
    )
    return agent
