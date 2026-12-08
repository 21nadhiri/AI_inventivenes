"""Full pipeline: problem -> contradiction (A) -> TRIZ parameters (B) -> principles (C).

Run with:  uv run ainv "your problem statement"
"""
import sys

from ainv.classify import classify
from ainv.extract import DEFAULT_PROBLEM, extract
from ainv.triz import PARAMETERS, describe, lookup


def main() -> None:
    problem = ' '.join(sys.argv[1:]) or DEFAULT_PROBLEM

    contradiction = extract(problem)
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
        print('  no principles - this cell of the matrix is empty')
    for line in describe(ids):
        print(f'  {line}')


if __name__ == '__main__':
    main()
