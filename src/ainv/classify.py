"""Step B: map a contradiction onto two of the 39 standard TRIZ parameters."""
from pydantic_ai import Agent, ModelSettings
from pydantic_ai.output import NativeOutput

from ainv.models import local_model
from ainv.schemas import Contradiction, ParameterPair
from ainv.triz import parameter_catalogue

INSTRUCTIONS = f"""You map engineering contradictions onto Altshuller's 39 standard
TRIZ parameters. You must choose two IDs from this list and nothing else:

{parameter_catalogue()}

The improving parameter is what the designer is deliberately trying to make better.
The worsening parameter is what degrades as a side effect. Think first, then commit
to two IDs."""

classifier = Agent(
    local_model(),
    output_type=NativeOutput(ParameterPair),
    model_settings=ModelSettings(temperature=0.0),
    system_prompt=INSTRUCTIONS,
)


def classify(c: Contradiction) -> ParameterPair:
    prompt = (
        f'Problem: {c.restated_problem}\n'
        f'Improving: {c.improving_feature}\n'
        f'Worsening: {c.worsening_feature}'
    )
    return classifier.run_sync(prompt).output
