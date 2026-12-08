import sys

from pydantic import BaseModel, Field
from pydantic_ai import Agent, ModelSettings
from pydantic_ai.output import NativeOutput

from ainv.extract import DEFAULT_PROBLEM, Contradiction, extractor
from ainv.models import local_model
from ainv.triz import PARAMETERS, describe, lookup, parameter_catalogue


class ParameterPair(BaseModel):
    """A contradiction expressed in the 39 standard TRIZ parameters."""

    reasoning: str = Field(description='Briefly, which standard parameters fit and why')
    improving_id: int = Field(ge=1, le=39, description='ID of the parameter to improve')
    worsening_id: int = Field(ge=1, le=39, description='ID of the parameter that degrades')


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


def main() -> None:
    problem = ' '.join(sys.argv[1:]) or DEFAULT_PROBLEM

    contradiction = extractor.run_sync(problem).output
    print('--- step A: contradiction ---')
    print(contradiction.model_dump_json(indent=2))

    pair = classify(contradiction)
    print('\n--- step B: standard parameters ---')
    print(f'  improving {pair.improving_id}: {PARAMETERS[pair.improving_id]}')
    print(f'  worsening {pair.worsening_id}: {PARAMETERS[pair.worsening_id]}')
    print(f'  reasoning: {pair.reasoning}')

    print('\n--- step C: matrix lookup (deterministic) ---')
    ids = lookup(pair.improving_id, pair.worsening_id)
    if not ids:
        print('  no principles - empty cell, or data/contradiction_matrix.csv not loaded')
    for line in describe(ids):
        print(f'  {line}')


if __name__ == '__main__':
    main()
