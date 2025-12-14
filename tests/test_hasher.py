from pathlib import Path
import hashlib
import sys

# Adiciona src ao caminho
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from antivirus.hasher import calculate_sha256

def test_calculate_sha256():
    # Cria arquivo temporário
    test_file = Path("tests/temp.txt")
    test_file.write_text("teste hashing")

    # Calcula hash
    hash_value = calculate_sha256(test_file)
    expected_hash = hashlib.sha256("teste hashing".encode("utf-8")).hexdigest()
    assert hash_value == expected_hash

    # Limpa arquivo temporário
    test_file.unlink()
