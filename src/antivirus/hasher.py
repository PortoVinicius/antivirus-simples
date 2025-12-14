from pathlib import Path
import hashlib


def calculate_sha256(file_path: Path, chunk_size: int = 8192) -> str:
    """
    Calcula o hash SHA256 de um arquivo.

    :param file_path: Caminho do arquivo
    :param chunk_size: Tamanho do bloco de leitura (bytes)
    :return: Hash SHA256 em hexadecimal
    """
    sha256 = hashlib.sha256()

    try:
        with file_path.open("rb") as file:
            while True:
                chunk = file.read(chunk_size)
                if not chunk:
                    break
                sha256.update(chunk)

    except (PermissionError, FileNotFoundError, IsADirectoryError):
        return ""

    return sha256.hexdigest()
