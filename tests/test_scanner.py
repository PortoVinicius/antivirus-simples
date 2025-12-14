from pathlib import Path
import sys

# Adiciona src ao caminho
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from antivirus.hasher import calculate_sha256
from antivirus.scanner import scan_directory

def test_scan_directory():
    # Cria arquivo temporário
    test_file = Path("tests/temp_scan.txt")
    test_file.write_text("teste scan")

    # Calcula hash e define como malicioso
    fake_hash = calculate_sha256(test_file)
    malicious_hashes = {fake_hash}

    # Executa scan no diretório de teste
    results = scan_directory(Path("tests"), malicious_hashes)

    # Verifica se arquivo foi detectado como INFECTED
    infected_files = [r for r in results if r["status"] == "INFECTED"]
    assert len(infected_files) == 1

    # Limpa arquivo temporário
    test_file.unlink()
