# Gestão da bibliografia

O arquivo canônico é `referencias.bib`, compilado com BibTeX e `abntex2cite` no sistema autor–data.

## Convenção de chaves

Use `sobrenomeAnoPalavra`, por exemplo:

```bibtex
@article{jafari2022carrageenans,
  ...
}
```

Não altere uma chave já citada sem atualizar todas as ocorrências no LaTeX.

## Fluxo recomendado

1. Manter uma coleção correspondente no Zotero ou JabRef.
2. Conferir DOI, autores, título, periódico, volume, páginas/número do artigo e ano.
3. Exportar apenas metadados para `referencias.bib`.
4. Não adicionar PDFs de artigos ao repositório.
5. Executar `python scripts/check_project.py` antes de cada versão de revisão.

## Regras de qualidade

- Uma referência deve estar no `.bib` apenas se for citada ou estiver em seleção ativa.
- Preferir DOI em vez de URLs longas quando ambos identificarem o mesmo artigo.
- Preservar capitalização necessária em títulos com chaves, por exemplo `{Raman}` e `{MC3T3}`.
- Não confiar cegamente em metadados exportados automaticamente.
- Registrar revisões sistemáticas e documentos institucionais com o tipo BibTeX adequado.
