import math
from agno.tools import Toolkit

class Calculator(Toolkit):
    def __init__(self, **kwargs):
        super().__init__(name="Calculator")
        self.register(self.calculate)

    def calculate(self, expression: str) -> str:
        """
        Evaluates a mathematical expression and returns the result.
        
        Args:
            expression: A valid mathematical expression as a string (e.g., '2 + 2', 'math.sqrt(16)').
        """
        try:
            # Using eval with math functions available
            # Note: In a production environment, this should use a safer parser like ast.literal_eval 
            # or a dedicated math parser to prevent arbitrary code execution.
            # Allowed built-ins
            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            result = eval(expression, {"__builtins__": {}}, allowed_names)
            return str(result)
        except Exception as e:
            return f"Error evaluating expression: {str(e)}"
