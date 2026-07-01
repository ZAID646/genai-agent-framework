import sys
from src.agent import Agent
from src.tools.calculator import CalculatorTool
from src.tools.web_search import WebSearchTool
from src.tools.file_reader import FileReaderTool
from src.tools.code_executor import CodeExecutorTool
from rich.console import Console
from rich.panel import Panel

console = Console()


def main():
    agent = Agent(tools=[CalculatorTool(), WebSearchTool(), FileReaderTool(), CodeExecutorTool()])
    console.print(Panel("Agent Framework CLI — type 'exit' to quit", style="bold green"))

    while True:
        task = console.input("\n[bold blue]Task:[/bold blue] ")
        if task.lower() in ("exit", "quit"):
            break
        with console.status("Thinking..."):
            result = agent.run(task)
        console.print(Panel(result, title="Result", style="cyan"))


if __name__ == "__main__":
    main()
