# Relatório de validação inicial

Data: 2026-07-21.

## Integridade estrutural

- 23 arquivos `.tex` verificados.
- 119 labels únicos.
- 20 entradas bibliográficas de base.
- Nenhum input ausente.
- Nenhum label duplicado.
- Nenhuma chave BibTeX duplicada.
- TODOs permanecem deliberadamente visíveis no modo rascunho.

## Compilação

Comando validado:

```bash
latexmk -pdf main.tex
```

Resultado: `build/main.pdf`, A4, 24 páginas na versão estrutural inicial.

Fluxo validado:

1. pdfLaTeX;
2. BibTeX com `abntex2-alf`;
3. recompilações para sumário, listas, labels e referências.

## Inspeção visual

Foram renderizadas e inspecionadas amostras de:

- capa;
- folha de rosto;
- agradecimentos;
- resumo;
- lista de abreviaturas;
- sumário;
- capítulos 8 e 9;
- bibliografia.

Não foram observados textos cortados, sobreposições, páginas fora do formato A4 ou referências ilegíveis.

## Observação sobre idioma

O ambiente de validação não possuía `brazil.ldf`. A classe local contém um fallback que permite a compilação estrutural e mantém os títulos em português. Em uma instalação normal do MiKTeX/TeX Live com o pacote de idioma português, o `babel` também fornecerá hifenização apropriada ao texto final.

## Validação ainda necessária no computador do autor

- compilar com a instalação pessoal de MiKTeX/TeX Live;
- confirmar se o editor abre o `main.tex` como arquivo raiz;
- revisar visualmente a capa e a folha de rosto contra o modelo oficial vigente;
- confirmar a redação institucional com a secretaria.

