from agno.agent import Agent
from agno.models.openai import OpenAIChat
from tools.calculator import Calculator
from tools.web_search import MockWebSearch
import config

def get_general_agent() -> Agent:
    """Returns a general purpose agent equipped with various tools."""
    model = OpenAIChat(
        id=config.MODEL_ID,
        api_key=config.OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1"
    )
    
    agent = Agent(
        name="GeneralAgent",
        model=model,
        tools=[Calculator(), MockWebSearch()],
        description="You are a general-purpose AI assistant. You can use the Calculator and WebSearch tools to help answer questions.",
        instructions=[
            "Use the Calculator tool for any math-related queries.",
            "Use the MockWebSearch tool to find information from the web.",
            "Provide clear, concise, and helpful answers."
        ],
        show_tool_calls=True,
        markdown=True
    )
    return agent
