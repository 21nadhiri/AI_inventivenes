"""Minimal check that Ollama is reachable and the agent runs."""

from pydantic_ai import Agent

from ainv.models import local_model

agent = Agent(local_model(), system_prompt='Answer in one short sentence.')

result = agent.run_sync('What is a technical contradiction in TRIZ?')
print(result.output)
print(result.usage)
