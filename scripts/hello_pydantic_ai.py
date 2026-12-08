"""Hello world for pydantic-ai: one structured answer from the local model."""

from pydantic import BaseModel
from pydantic_ai import Agent

from ainv.models import local_model


class CityInfo(BaseModel):
    city: str
    country: str


agent = Agent(local_model(), output_type=CityInfo)

result = agent.run_sync('Which city hosted the 2012 Summer Olympics?')
print(result.output)
