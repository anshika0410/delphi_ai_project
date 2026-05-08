from agno.tools import Toolkit
import json

class MockWebSearch(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="MockWebSearch")
        self.register(self.search)
        
    def search(self, query: str) -> str:
        """
        Mock search tool that returns a dummy result based on the query.
        
        Args:
            query: The search query string.
        """
        # Mock logic
        query_lower = query.lower()
        if "agno" in query_lower:
            result = "Agno Agent OS is a powerful framework for building and orchestrating AI agents."
        elif "openrouter" in query_lower:
            result = "OpenRouter provides an API to access many open and closed LLMs, including free models."
        elif "python" in query_lower:
            result = "Python is a high-level, general-purpose programming language widely used in AI."
        else:
            result = f"Found 3 relevant results for '{query}'. Information includes general details about the topic."
            
        return json.dumps({
            "query": query,
            "results": [result],
            "status": "success"
        })
