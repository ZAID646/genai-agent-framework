import subprocess
from src.tools import BaseTool


class CodeExecutorTool(BaseTool):
    name = "code_executor"
    description = "Execute Python code and return the result. Input: Python code as string."

    def run(self, code: str) -> str:
        try:
            result = subprocess.run(
                ["python3", "-c", code],
                capture_output=True,
                text=True,
                timeout=10,
            )
            output = result.stdout or result.stderr
            return output[:2000]
        except Exception as e:
            return f"Execution error: {e}"
