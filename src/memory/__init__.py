from src.models import Message


class Memory:
    def __init__(self, max_messages: int = 20):
        self.messages: list[Message] = []
        self.max_messages = max_messages

    def add(self, role: str, content: str):
        self.messages.append(Message(role=role, content=content))
        if len(self.messages) > self.max_messages:
            summary = self.summarize()
            self.messages = [Message(role="system", content=f"Previous summary: {summary}")]

    def get_history(self) -> list[dict]:
        return [{"role": m.role, "content": m.content} for m in self.messages]

    def summarize(self) -> str:
        relevant = [m for m in self.messages if m.role != "system"]
        return " | ".join(f"{m.role}: {m.content[:100]}" for m in relevant[-4:])

    def clear(self):
        self.messages.clear()
