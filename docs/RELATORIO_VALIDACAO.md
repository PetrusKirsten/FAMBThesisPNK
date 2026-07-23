# Relatório de validação

Última atualização: 2026-07-23.

## Integridade estrutural

- 23 arquivos `.tex` verificados.
- 149 labels únicos.
- 37 entradas bibliográficas.
- Nenhum input ausente.
- Nenhuma figura ausente.
- Nenhum label duplicado.
- Nenhuma chave BibTeX duplicada.
- TODOs permanecem deliberadamente visíveis no modo rascunho.

## Compilação

Comando validado:

```bash
latexmk -pdf main.tex
```

Resultado atual: `build/main.pdf`, A4, 54 páginas e 24 figuras listadas.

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
- Capítulo 5, incluindo screening, curvas reológicas completas, compressão,
  fotografias de falha, espectros Raman, PCA, mapas Raman e desejabilidade;
- transição do Capítulo 5 para o Capítulo 6;
- capítulos 8 e 9;
- bibliografia;
- folha divisória e seis figuras do Apêndice A.

Não foram observados textos cortados, sobreposições, páginas fora do formato A4 ou referências ilegíveis.
As figuras do Capítulo 5 foram mantidas antes da conclusão parcial e não
avançam para o Capítulo 6. As imagens do apêndice respeitam simultaneamente a
largura da mancha gráfica e a altura útil da página.

## Observação sobre idioma

O ambiente de validação não possuía `brazil.ldf`. A classe local contém um fallback que permite a compilação estrutural e mantém os títulos em português. Em uma instalação normal do MiKTeX/TeX Live com o pacote de idioma português, o `babel` também fornecerá hifenização apropriada ao texto final.

## Validação ainda necessária no computador do autor

- compilar com a instalação pessoal de MiKTeX/TeX Live;
- confirmar se o editor abre o `main.tex` como arquivo raiz;
- revisar visualmente a capa e a folha de rosto contra o modelo oficial vigente;
- confirmar a redação institucional com a secretaria.
