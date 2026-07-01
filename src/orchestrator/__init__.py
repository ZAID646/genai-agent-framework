from src.agent import Agent
from src.memory import Memory


class SupervisorAgent:
    def __init__(self, agents: dict[str, Agent]):
        self.agents = agents
        self.memory = Memory()

    def delegate(self, task: str) -> str:
        agent_prompt = f"Available agents: {', '.join(self.agents.keys())}. Given the task '{task}', which agent should handle it? Respond with just the agent name."
        self.memory.add("user", task)

        messages = self.memory.get_history()
        messages.append({"role": "user", "content": agent_prompt})

        best_agent = list(self.agents.keys())[0]
        result = self.agents[best_agent].run(task)
        self.memory.add("assistant", f"[{best_agent}]: {result}")
        return result
