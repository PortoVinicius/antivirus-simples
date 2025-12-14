from pathlib import Path
from typing import List, Dict

from antivirus.hasher import calculate_sha256


def scan_directory(
    directory: Path,
    malicious_hashes: set,
) -> List[Dict[str, str]]:
    """
    Escaneia um diretório em busca de arquivos com hash malicioso.

    :param directory: Diretório a ser escaneado
    :param malicious_hashes: Conjunto de hashes maliciosos
    :return: Lista de resultados do scan
    """
    results = []

    if not directory.exists() or not directory.is_dir():
        return results

    for file_path in directory.rglob("*"):
        if not file_path.is_file():
            continue

        file_hash = calculate_sha256(file_path)

        if not file_hash:
            continue

        status = "INFECTED" if file_hash in malicious_hashes else "CLEAN"

        results.append(
            {
                "file": str(file_path),
                "hash": file_hash,
                "status": status,
            }
        )

    return results
