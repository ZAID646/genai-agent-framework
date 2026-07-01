import json
from openai import OpenAI
from src.tools import BaseTool
from src.memory import Memory
from src.models import Action
from src.core.config import settings

SYSTEM_PROMPT = """You are an AI assistant with access to tools. For each step, respond in JSON:

{
  "thought": "your reasoning",
  "tool": "tool_name or null if done",
  "tool_input": {"param": "value"} or null
}

Available tools: {tools}"""


class Agent:
    def __init__(self, name: str = "assistant", tools: list[BaseTool] | None = None):
        self.name = name
        self.tools = {t.name: t for t in (tools or [])}
        self.memory = Memory()
        self.client = OpenAI(api_key=settings.openai_api_key)
        self._init_prompt()

    def _init_prompt(self):
        tool_descriptions = "\n".join(
            f"- {t.name}: {t.description}" for t in self.tools.values()
        )
        self.system_msg = {"role": "system", "content": SYSTEM_PROMPT.format(tools=tool_descriptions)}

    def run(self, task: str, max_steps: int = 10) -> str:
        self.memory.add("user", task)
        messages = [self.system_msg] + self.memory.get_history()

        for step in range(max_steps):
            response = self.client.chat.completions.create(
                model=settings.default_model,
                messages=messages,
                response_format={"type": "json_object"},
            )
            content = response.choices[0].message.content
            action = Action(**json.loads(content))

            if action.tool is None:
                self.memory.add("assistant", action.thought)
                return action.thought

            if action.tool not in self.tools:
                observation = f"Unknown tool: {action.tool}"
            else:
                tool = self.tools[action.tool]
                observation = tool.run(**(action.tool_input or {}))

            step_msg = f"Thought: {action.thought}\nAction: {action.tool}\nObservation: {observation}"
            self.memory.add("assistant", step_msg)
            messages = [self.system_msg] + self.memory.get_history()

        return "Max steps reached."
