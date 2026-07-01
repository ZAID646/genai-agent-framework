from src.tools import BaseTool


class CalculatorTool(BaseTool):
    name = "calculator"
    description = "Evaluate mathematical expressions. Input: a mathematical expression string."

    def run(self, expression: str) -> str:
        try:
            result = eval(expression, {"__builtins__": {}}, {})
            return str(result)
        except Exception as e:
            return f"Error: {e}"
