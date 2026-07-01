# Agent Framework

Multi-agent framework with tool use, memory, planning, and supervisor orchestration.

## Features

- **Tool Registry** — Easily extensible `BaseTool` interface
- **ReAct Planning** — LLM reasons, acts, observes in a loop
- **Memory** — Conversation history with automatic summarization
- **Multi-Agent** — Supervisor delegates tasks to specialized sub-agents
- **CLI + API** — Interactive CLI and FastAPI server

## Quick Start

```bash
pip install -e .
cp .env.example .env
# Edit .env with your OpenAI API key

# CLI mode
python -m src.cli

# API mode
uvicorn src.app:app --reload --port 8000
```

## Creating a Tool

```python
from src.tools import BaseTool

class MyTool(BaseTool):
    name = "my_tool"
    description = "What this tool does"

    def run(self, param: str) -> str:
        return f"Result: {param}"

agent = Agent(tools=[MyTool(), CalculatorTool()])
```

## API

| Method | Endpoint | Description |
|---|---|---|
| POST | `/run` | Run an agent task |
| POST | `/reset` | Clear agent memory |

## Example

```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"task": "Calculate 15 * 7 + 3"}'
```
