
# Antivírus Simples (Projeto Educacional)

Projeto educacional de um antivírus simples em Python, criado para fins de aprendizado e portfólio.  
O sistema é modular, testável e roda no Linux/Ubuntu (pode ser adaptado para Windows).

---

## ⚡ Funcionalidades

- Calcula o hash SHA256 de arquivos (`hasher.py`)  
- Carrega base de assinaturas de malware (`signatures.py`)  
- Varre diretórios recursivamente (`scanner.py`)  
- Exibe relatório de arquivos limpos/infectados (`report.py`)  
- CLI funcional (`cli.py`) para rodar o antivírus  

---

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

- `src/` → código principal  
- `data/` → arquivo de assinaturas (`signatures.json`)  
- `tests/` → testes automatizados  
- `README.md` → documentação  

---

## 🚀 Como rodar

1. Crie e ative a venv:

```bash
python3 -m venv venv
source venv/bin/activate
```

## Rodar o antivírus via CLI:
```bash
cd src
python3 -m antivirus.cli . --signatures ../data/signatures.json
```#antivirus-simples
