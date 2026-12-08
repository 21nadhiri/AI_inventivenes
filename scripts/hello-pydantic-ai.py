from dotenv import load_dotenv
from pydantic_ai import Agent

load_dotenv()

MODEL_NAME = "gemma3:1b"

agent = Agent(f'ollama:{MODEL_NAME}')
result = agent.run_sync("Tell me a joke.")
print(result)
