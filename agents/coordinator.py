import json
from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agents.retriever_agent import get_retriever_agent
from agents.general_agent import get_general_agent
import config

class QueryClassification(BaseModel):
    category: str = Field(..., description="The category of the query. Must be one of: 'RAG', 'MATH', 'WEB_SEARCH', 'GENERAL'.")
    reasoning: str = Field(..., description="Brief reasoning for the classification.")

class Coordinator:
    """Coordinates and routes queries to the appropriate specialized agent."""
    
    def __init__(self):
        self.model = OpenAIChat(
            id=config.MODEL_ID,
            api_key=config.OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1"
        )
        self.classifier_agent = Agent(
            name="ClassifierAgent",
            model=self.model,
            description="You are a routing agent. Your job is to classify user queries to determine the best agent to handle them.",
            instructions=[
                "Classify the query into one of the following categories:",
                "- 'RAG': If the query asks about local documents, a specific text, or requires internal knowledge base lookup.",
                "- 'MATH': If the query is a mathematical calculation or equation.",
                "- 'WEB_SEARCH': If the query requires finding up-to-date information on the internet.",
                "- 'GENERAL': If it is a simple conversational query or general knowledge that doesn't fit the above."
            ],
            response_model=QueryClassification
        )
        
        self.retriever = get_retriever_agent()
        self.general = get_general_agent()

    def process_query(self, query: str) -> dict:
        """Classifies the query, routes it to the appropriate agent, and returns the response."""
        
        # 1. Classify the query
        classification_response = self.classifier_agent.run(query)
        # Handle cases where the response might not be parsed correctly into the Pydantic model directly
        if hasattr(classification_response, 'content') and isinstance(classification_response.content, QueryClassification):
            category = classification_response.content.category
            reasoning = classification_response.content.reasoning
        else:
            # Fallback parsing if needed, though response_model should enforce it
            try:
                data = json.loads(classification_response.content)
                category = data.get("category", "GENERAL")
                reasoning = data.get("reasoning", "Fallback parsing")
            except:
                category = "GENERAL"
                reasoning = "Failed to parse classification."

        # 2. Route the query
        if category == "RAG":
            handling_agent = self.retriever
        else:
            handling_agent = self.general
            
        # 3. Get the final answer
        final_response = handling_agent.run(query)
        
        # Extract run info (like tool calls and context) if available
        # This will be printed nicely in the UI
        
        return {
            "query": query,
            "classification": {
                "category": category,
                "reasoning": reasoning
            },
            "handling_agent": handling_agent.name,
            "final_answer": final_response.content,
            "agent_run_response": final_response
        }
