"""TRIZ vocabulary and contradiction-matrix lookup.

The 39 parameters and 40 principles are Altshuller's standard lists.
The 39x39 contradiction matrix is loaded from the copy bundled with pytriz.
"""
import csv
import importlib.resources

PARAMETERS: dict[int, str] = {
    1: 'Weight of moving object',
    2: 'Weight of stationary object',
    3: 'Length of moving object',
    4: 'Length of stationary object',
    5: 'Area of moving object',
    6: 'Area of stationary object',
    7: 'Volume of moving object',
    8: 'Volume of stationary object',
    9: 'Speed',
    10: 'Force (Intensity)',
    11: 'Stress or pressure',
    12: 'Shape',
    13: "Stability of the object's composition",
    14: 'Strength',
    15: 'Duration of action of moving object',
    16: 'Duration of action of stationary object',
    17: 'Temperature',
    18: 'Illumination intensity',
    19: 'Use of energy by moving object',
    20: 'Use of energy by stationary object',
    21: 'Power',
    22: 'Loss of energy',
    23: 'Loss of substance',
    24: 'Loss of information',
    25: 'Loss of time',
    26: 'Quantity of substance',
    27: 'Reliability',
    28: 'Measurement accuracy',
    29: 'Manufacturing precision',
    30: 'Object-affected harmful factors',
    31: 'Object-generated harmful factors',
    32: 'Ease of manufacture',
    33: 'Ease of operation',
    34: 'Ease of repair',
    35: 'Adaptability or versatility',
    36: 'Device complexity',
    37: 'Difficulty of detecting and measuring',
    38: 'Extent of automation',
    39: 'Productivity',
}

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


def parameter_catalogue() -> str:
    """The 39 parameters as a numbered list, for use inside a system prompt."""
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
