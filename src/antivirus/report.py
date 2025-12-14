from typing import List, Dict


def print_scan_results(results: List[Dict[str, str]]) -> None:
    """
    Imprime os resultados do scan de forma organizada.

    :param results: Lista de dicionários com 'file', 'hash' e 'status'
    """
    if not results:
        print("Nenhum arquivo escaneado.")
        return

    infected_count = 0
    total_files = len(results)

    print(f"Scan concluído. {total_files} arquivo(s) verificado(s).")
    print("-" * 60)

    for item in results:
        status_symbol = "❌" if item["status"] == "INFECTED" else "✅"
        print(f"{status_symbol} {item['file']} - {item['status']}")

        if item["status"] == "INFECTED":
            infected_count += 1

    print("-" * 60)
    print(f"Arquivos infectados: {infected_count}")
