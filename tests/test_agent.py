from src.agent import Agent
from src.tools.calculator import CalculatorTool


def test_agent():
    agent = Agent(tools=[CalculatorTool()])
    result = agent.run("What is 2 + 2?")
    assert "4" in result
    print("Agent test passed!")
