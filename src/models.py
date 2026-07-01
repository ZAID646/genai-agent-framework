from pydantic import BaseModel


class Message(BaseModel):
    role: str
    content: str


class ToolCall(BaseModel):
    tool: str
    args: dict


class Action(BaseModel):
    thought: str
    tool: str | None = None
    tool_input: dict | None = None
    observation: str | None = None
