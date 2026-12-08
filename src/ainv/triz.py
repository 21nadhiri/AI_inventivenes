"""TRIZ vocabulary and contradiction-matrix lookup. No LLM calls in here.

- The 39 parameters come from data/parameters.json (MATRIZ wiki, CC licence).
- The 40 principles are Altshuller's standard list.
- The 39x39 contradiction matrix is the copy bundled with pytriz.
"""
import csv
import importlib.resources
import json
from pathlib import Path

from ainv.settings import PROJECT_ROOT

PARAMETERS_PATH = PROJECT_ROOT / 'data' / 'parameters.json'


def load_parameters(path: Path = PARAMETERS_PATH) -> list[dict]:
    """Raw parameter records: {'id', 'name', 'description', 'examples'}."""
    with open(path, encoding='utf-8') as f:
        return json.load(f)['parameters']


PARAMETER_RECORDS = load_parameters()
PARAMETERS: dict[int, str] = {p['id']: p['name'] for p in PARAMETER_RECORDS}

PRINCIPLES: dict[int, str] = {
    1: 'Segmentation', 2: 'Taking out', 3: 'Local quality', 4: 'Asymmetry',
    5: 'Merging', 6: 'Universality', 7: 'Nested doll', 8: 'Anti-weight',
    9: 'Preliminary anti-action', 10: 'Preliminary action',
    11: 'Beforehand cushioning', 12: 'Equipotentiality',
    13: 'The other way round', 14: 'Spheroidality / curvature', 15: 'Dynamics',
    16: 'Partial or excessive actions', 17: 'Another dimension',
    18: 'Mechanical vibration', 19: 'Periodic action',
    20: 'Continuity of useful action', 21: 'Skipping', 22: 'Blessing in disguise',
    23: 'Feedback', 24: 'Intermediary', 25: 'Self-service', 26: 'Copying',
    27: 'Cheap short-living objects', 28: 'Mechanics substitution',
    29: 'Pneumatics and hydraulics', 30: 'Flexible shells and thin films',
    31: 'Porous materials', 32: 'Colour changes', 33: 'Homogeneity',
    34: 'Discarding and recovering', 35: 'Parameter changes',
    36: 'Phase transitions', 37: 'Thermal expansion', 38: 'Strong oxidants',
    39: 'Inert atmosphere', 40: 'Composite materials',
}


def parameter_catalogue(with_descriptions: bool = True) -> str:
    """The 39 parameters as a numbered list, for use inside a system prompt."""
    if with_descriptions:
        return '\n'.join(
            f"{p['id']}. {p['name']}: {p['description']}" for p in PARAMETER_RECORDS
        )
    return '\n'.join(f'{i}. {name}' for i, name in PARAMETERS.items())


def load_matrix() -> dict[tuple[int, int], list[int]]:
    """Load Altshuller's contradiction matrix from pytriz's bundled CSV.

    The CSV is a 39x39 grid separated by ';': row = improving parameter,
    column = worsening parameter, each cell like "10, 36, 37, 40" (may be empty).
    """
    ref = importlib.resources.files('pytriz.resources') / 'matrix_values.csv'
    with ref.open(encoding='utf-8-sig') as fh:  # utf-8-sig strips the BOM
        rows = list(csv.reader(fh, delimiter=';'))
    matrix: dict[tuple[int, int], list[int]] = {}
    for improving, row in enumerate(rows, start=1):
        for worsening, cell in enumerate(row, start=1):
            ids = [int(t) for t in cell.replace(',', ' ').split()]
            if ids:
                matrix[(improving, worsening)] = ids
    return matrix


MATRIX = load_matrix()


def lookup(improving: int, worsening: int) -> list[int]:
    """Principle numbers for a contradiction. Empty list means an empty cell."""
    if improving == worsening:
        return []
    return MATRIX.get((improving, worsening), [])


def describe(principle_ids: list[int]) -> list[str]:
    return [f'{i}. {PRINCIPLES[i]}' for i in principle_ids if i in PRINCIPLES]
