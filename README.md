# FAMBThesisPNK

Projeto LaTeX da tese de doutorado de **Petrus do Nascimento Kirsten**, no Programa de Pós-Graduação em Física Aplicada à Medicina e Biologia (FAMB), FFCLRP-USP.

O repositório foi estruturado para separar texto, configuração, bibliografia, figuras, tabelas, scripts, documentação e dados. A arquitetura científica é híbrida: capítulos experimentais autocontidos conectados por uma introdução geral e por uma discussão integrativa.

## Começo rápido

### Opção 1 — `latexmk` (recomendada)

```bash
latexmk -pdf main.tex
```

O PDF será gerado em `build/main.pdf`.

### Opção 2 — `make`

```bash
make pdf
```

Para limpar os auxiliares:

```bash
make clean
```

No Windows, o comando `latexmk -pdf main.tex` funciona diretamente no PowerShell, desde que o MiKTeX ou TeX Live esteja no `PATH`.

## Dependências LaTeX

Recomenda-se uma instalação atualizada do **MiKTeX** ou **TeX Live** com:

- `abntex2` e `abntex2cite`;
- suporte de idioma português para `babel`;
- `latexmk` e BibTeX;
- pacotes usuais de tabelas, figuras e matemática.

O projeto inclui cópias locais de `abntex2.cls` e `abntex2cite.sty`, preservadas do template de origem para aumentar a portabilidade. Em uma instalação completa, as versões do sistema também podem ser usadas depois de uma atualização controlada.

## Onde editar

- `main.tex`: ordem dos elementos e capítulos;
- `config/metadata.tex`: autor, título, orientadoras, instituição e modo rascunho;
- `capitulos/`: texto científico;
- `pre-textuais/`: resumo, abstract e elementos opcionais;
- `bibliografia/referencias.bib`: base bibliográfica canônica;
- `figuras/` e `tabelas/`: materiais finais da tese;
- `docs/`: pendências, decisões, fontes, cronograma e arquitetura;
- `scripts/`: análises e geração reprodutível de figuras.

## Modo rascunho

Em `config/metadata.tex`, use:

```latex
\thesisdrafttrue
```

Isso exibe notas azuis de estrutura e comandos `\TODO{...}`. Antes do depósito, altere para:

```latex
\thesisdraftfalse
```

## Convenções

- Capítulos: `chap:<assunto>`
- Seções: `sec:<assunto>`
- Figuras: `fig:<assunto>`
- Tabelas: `tab:<assunto>`
- Equações: `eq:<assunto>`
- Apêndices: `app:<assunto>`
- Referências BibTeX: `sobrenomeAnoPalavra`

Não use espaços, acentos ou numeração do capítulo nos labels. Exemplo: `fig:raman-mapa-pca`.

## Política de arquivos

PDFs de artigos, teses de referência, dados brutos, arquivos sensíveis e planilhas grandes não devem entrar automaticamente no GitHub. Registre-os em `docs/INVENTARIO_FONTES.md` e mantenha os originais em armazenamento institucional ou local com backup.

## Publicação posterior no GitHub

Depois de conferir a pasta, crie no GitHub um repositório **privado e vazio** chamado `FAMBThesisPNK`. Na pasta do projeto:

```bash
git init -b main
git add .
git commit -m "chore: initialize FAMB thesis project"
git remote add origin https://github.com/PetrusKirsten/FAMBThesisPNK.git
git push -u origin main
```

Antes do primeiro `git add`, rode `git status` e confirme que nenhum dado bruto, PDF de referência ou documento sensível entrou no conjunto.

