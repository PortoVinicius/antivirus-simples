## 🗂 Estrutura do projeto

```bash
antivirus-simples/
├── README.md
├── .gitignore
├── requirements.txt
├── setup.py                (opcional, mas profissional)
├── venv/                   (não sobe no git)
│
├── src/
│   ├── antivirus/
│   │   ├── __init__.py
│   │   ├── scanner.py      # varredura de arquivos
│   │   ├── hasher.py       # cálculo de hash
│   │   ├── signatures.py  # base de assinaturas
│   │   ├── report.py      # geração de relatório
│   │   └── cli.py         # interface de linha de comando
│
├── data/
│   └── signatures.json    # hashes maliciosos (fake/estudo)
│
├── tests/
│   ├── test_scanner.py
│   └── test_hasher.py
│
└── docs/
    └── arquitetura.md
```
