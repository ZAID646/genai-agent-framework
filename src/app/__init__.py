from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agent import Agent
from src.tools.calculator import CalculatorTool
from src.tools.web_search import WebSearchTool
from src.tools.file_reader import FileReaderTool
from src.tools.code_executor import CodeExecutorTool

app = FastAPI(title="Agent Framework API", version="0.1.0")

agent = Agent(tools=[CalculatorTool(), WebSearchTool(), FileReaderTool(), CodeExecutorTool()])


class TaskRequest(BaseModel):
    task: str


class TaskResponse(BaseModel):
    result: str


@app.post("/run", response_model=TaskResponse)
async def run_agent(request: TaskRequest):
    result = agent.run(request.task)
    return TaskResponse(result=result)


@app.post("/reset")
async def reset_agent():
    agent.memory.clear()
    return {"status": "ok"}
