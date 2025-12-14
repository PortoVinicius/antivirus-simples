import argparse
from pathlib import Path

from antivirus.signatures import load_signatures
from antivirus.scanner import scan_directory
from antivirus.report import print_scan_results


def main():
    parser = argparse.ArgumentParser(
        description="Antivírus simples (projeto educacional)"
    )

    parser.add_argument(
        "path",
        type=str,
        help="Diretório a ser escaneado",
    )

    parser.add_argument(
        "--signatures",
        type=str,
        default="data/signatures.json",
        help="Caminho do arquivo de assinaturas",
    )

    args = parser.parse_args()

    scan_path = Path(args.path)
    signatures_path = Path(args.signatures)

    malicious_hashes = load_signatures(signatures_path)

    results = scan_directory(scan_path, malicious_hashes)

    print_scan_results(results)


if __name__ == "__main__":
    main()
