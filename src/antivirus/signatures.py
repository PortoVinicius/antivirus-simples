import json
from pathlib import Path
from typing import Set


def load_signatures(file_path: Path) -> Set[str]:
    """
    Carrega hashes maliciosos a partir de um arquivo JSON.

    :param file_path: Caminho do arquivo de assinaturas
    :return: Conjunto de hashes (set)
    """
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return set(data.get("hashes", []))

    except (FileNotFoundError, json.JSONDecodeError):
        return set()
