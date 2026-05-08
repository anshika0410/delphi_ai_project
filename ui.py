from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text
import json

console = Console()

class UI:
    """Handles the user interface display using rich."""
    
    @staticmethod
    def print_welcome():
        console.print(Panel.fit(
            "[bold cyan]AI Research Assistant[/bold cyan]\n"
            "Powered by Agno Agent OS, OpenRouter, and DuckDB.\n"
            "Type 'quit' or 'exit' to leave.",
            border_style="cyan"
        ))
        
    @staticmethod
    def print_processing(query: str):
        console.print(f"\n[bold yellow]Processing query:[/bold yellow] {query}")
        
    @staticmethod
    def print_classification(category: str, reasoning: str):
        console.print(f"[bold blue]Category:[/bold blue] {category}")
        console.print(f"[bold blue]Reasoning:[/bold blue] {reasoning}")
        
    @staticmethod
    def print_agent_info(handling_agent: str):
        console.print(f"[bold magenta]Handling Agent:[/bold magenta] {handling_agent}\n")
        
    @staticmethod
    def print_context(agent_run_response):
        """Attempts to extract and print retrieved chunks if RAG was used."""
        # Agno stores tool calls in the run response. We can extract the RAGSearchTool outputs.
        found_context = False
        if hasattr(agent_run_response, "messages") and agent_run_response.messages is not None:
            for msg in agent_run_response.messages:
                if msg.role == "tool" and hasattr(msg, "tool_name") and msg.tool_name == "RAGSearch":
                    found_context = True
                    try:
                        results = json.loads(msg.content)
                        console.print("[bold green]Retrieved Context (RAG):[/bold green]")
                        for idx, res in enumerate(results):
                            score = res.get('score', 'N/A')
                            if isinstance(score, float):
                                score = f"{score:.3f}"
                            console.print(f"  [dim]Chunk {idx+1} (Score: {score}):[/dim] {res.get('content', '')[:150]}...")
                    except Exception:
                        console.print(f"[dim]Raw Context Output: {msg.content}[/dim]")
        
        if not found_context:
            console.print("[dim]No local RAG context was retrieved for this query.[/dim]")
            
        console.print("") # Empty line for spacing
        
    @staticmethod
    def print_final_answer(answer: str):
        if answer is None:
            answer = "Error: The model returned an empty response. Please check your API key or model endpoint."
        console.print(Panel(
            Markdown(answer),
            title="[bold green]Final Answer[/bold green]",
            border_style="green"
        ))
        
    @staticmethod
    def print_error(error_msg: str):
        console.print(f"[bold red]Error:[/bold red] {error_msg}")
