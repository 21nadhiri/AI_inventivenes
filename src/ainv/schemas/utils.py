import json
from pathlib import Path

from ainv.settings import PROJECT_ROOT

PARAMETERS_PATH = PROJECT_ROOT / 'data' / 'parameters.json'


def load_parameters(path: Path = PARAMETERS_PATH) -> str:
    """The TRIZ parameters as 'id: name - description' lines, for a prompt."""
    with open(path, encoding='utf-8') as f:
        parameters = json.load(f)['parameters']
    return '\n'.join(f"{p['id']}: {p['name']} - {p['description']}" for p in parameters)


if __name__ == '__main__':
    print(load_parameters())
