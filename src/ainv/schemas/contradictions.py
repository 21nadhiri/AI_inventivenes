import sys

from pydantic_ai import Agent, ModelSettings
from pydantic_ai.output import NativeOutput

from ainv.extract import DEFAULT_PROBLEM
from ainv.models import local_model
from ainv.schemas.contradiction import ConflictingPair
from ainv.schemas.utils import load_parameters

SYSTEM_MESSAGE = f"""You are a TRIZ analyst. From the given problem, extract the IDs of
the parameters to improve and the parameters to preserve. Use only IDs from this list
of typical TRIZ parameters:

{load_parameters()}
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
