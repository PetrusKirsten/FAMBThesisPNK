# Dados

Esta pasta é ignorada pelo Git por padrão. Use-a apenas como ponto local de trabalho, nunca como único backup.

Estrutura local sugerida:

```text
dados/
├── brutos/          # imutáveis; cópia do instrumento/origem
├── intermediarios/  # transformações rastreáveis
├── processados/     # bases prontas para análise
└── dicionarios/     # definição de colunas, unidades e códigos
```

Regras:

1. Nunca sobrescrever dado bruto.
2. Não inserir identificadores pessoais ou dados sensíveis no GitHub.
3. Cada base processada deve poder ser reconstruída por script.
4. Documentar exclusões e outliers, preservando a observação original.
5. Manter backup institucional ou em armazenamento confiável.

