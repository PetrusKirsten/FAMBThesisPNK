# Scripts e análises

Organize scripts por capítulo ou pergunta científica. Cada análise deve registrar:

- arquivo de entrada e versão;
- filtros e exclusões;
- unidade experimental e réplicas;
- teste estatístico;
- versão das bibliotecas;
- arquivo de saída;
- legenda ou seção da tese associada.

Sugestão de nomes:

```text
scripts/
├── cap04_screening/
├── cap05_st_car/
├── cap06_mc3t3/
├── cap07_condrocitos/
└── check_project.py
```

Crie um ambiente Python com:

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

Notebooks são úteis para exploração, mas toda figura final deve poder ser regenerada por uma execução documentada.

