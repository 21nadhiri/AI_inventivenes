"""Lab 4 exercise: extract the IDs of the parameters to improve and to preserve."""
import sys

from pydantic_ai import Agent, ModelSettings
from pydantic_ai.output import NativeOutput

from ainv.extract import DEFAULT_PROBLEM
from ainv.models import local_model
from ainv.schemas import ConflictingPair
from ainv.triz import parameter_catalogue

SYSTEM_MESSAGE = f"""You are a TRIZ analyst. From the given problem, extract the IDs of
the parameters to improve and the parameters to preserve. Use only IDs from this list
of typical TRIZ parameters:

{parameter_catalogue()}
"""

extractor = Agent(
    local_model(),
    output_type=NativeOutput(ConflictingPair),
    model_settings=ModelSettings(temperature=0.0),
    instructions=SYSTEM_MESSAGE,
)


def main() -> None:
    problem = ' '.join(sys.argv[1:]) or DEFAULT_PROBLEM
    result = extractor.run_sync(problem)
    print(result.output.model_dump_json(indent=2))


if __name__ == '__main__':
    main()
