import sys
from agents.coordinator import Coordinator
from ui import UI
from rich.prompt import Prompt

def main():
    try:
        coordinator = Coordinator()
    except Exception as e:
        UI.print_error(f"Failed to initialize the system. Did you set OPENROUTER_API_KEY?\nDetails: {str(e)}")
        sys.exit(1)
        
    UI.print_welcome()
    
    while True:
        try:
            query = Prompt.ask("\n[bold green]Ask Research Assistant[/bold green]")
            if not query.strip():
                continue
                
            if query.lower() in ['quit', 'exit', 'q']:
                break
                
            UI.print_processing(query)
            
            # Process query
            result = coordinator.process_query(query)
            
            # Display results
            UI.print_classification(
                category=result["classification"]["category"],
                reasoning=result["classification"]["reasoning"]
            )
            UI.print_agent_info(result["handling_agent"])
            
            # Display context if RAG was used
            UI.print_context(result["agent_run_response"])
            
            # Display final answer
            UI.print_final_answer(result["final_answer"])
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            UI.print_error(str(e))

if __name__ == "__main__":
    main()
