import sys

from pydantic import BaseModel, Field
from pydantic_ai import Agent, ModelSettings
from pydantic_ai.output import NativeOutput

from ainv.models import local_model


class Contradiction(BaseModel):
    """A TRIZ technical contradiction extracted from a problem statement."""

    improving_feature: str = Field(description='The parameter we want to improve')
    worsening_feature: str = Field(description='The parameter that degrades as a result')
    restated_problem: str = Field(description='One neutral sentence restating the problem')
    confidence: float = Field(ge=0, le=1, description='How clear the contradiction is')


extractor = Agent(
    local_model(),
    output_type=NativeOutput(Contradiction),
    model_settings=ModelSettings(temperature=0.0),
    system_prompt=(
        'You are a TRIZ analyst. Given an engineering problem, identify the single '
        'core technical contradiction: one parameter that improves and one that '
        'degrades as a direct consequence. Use concrete engineering language.'
    ),
)

DEFAULT_PROBLEM = (
    'We want the drone frame to be lighter so flight time increases, '
    'but a lighter frame flexes and the camera footage becomes shaky.'
)


def main() -> None:
    problem = ' '.join(sys.argv[1:]) or DEFAULT_PROBLEM
    result = extractor.run_sync(problem)
    print(result.output.model_dump_json(indent=2))
    print(result.usage, file=sys.stderr)


if __name__ == '__main__':
    main()
