# Registro de Decisões da Tese

| Data | Decisão | Justificativa | Impacto | Reversível? | Documentos relacionados |
|---|---|---|---|---|---|
| 2026-07-21 | Criar o projeto independente `FAMBThesisPNK` | Separar a tese do histórico pesado e dos resíduos do `MonografiaABNT` | Base limpa e versionável | Sim | Template original; README |
| 2026-07-21 | Não realizar novos ensaios biológicos com St:Car | Evitar expansão de escopo sem necessidade para a conclusão central | Integração St:Car–biologia será conceitual | Não, salvo nova decisão formal | Prompt-mestre |
| 2026-07-21 | Manter St:Car como núcleo físico-químico | É o braço mais maduro e contém a relação estrutura–topologia–desempenho | Capítulo 5 será fonte do eixo de engenharia | Não | Manuscrito CARBPOL-D-26-04285 |
| 2026-07-21 | Usar MC3T3-E1 e condrócitos como braço biológico | Permite comparar bioatividade em contextos ósseo e cartilaginoso | Capítulos 6 e 7 independentes, conectados no capítulo 8 | Não | Prompt-mestre |
| 2026-07-21 | Tratar o meio mineralizante de condrócitos como desafio pró-calcificante | Evitar a afirmação inadequada de “osteogênese de condrócitos” | Redação, marcadores e interpretação mais rigorosos | Não | Prompt-mestre |
| 2026-07-21 | Construir uma tese contínua, não uma simples tese por artigos | Os braços surgiram em momentos distintos, mas respondem a uma hipótese comum | Reorganização e tradução do manuscrito St:Car | Não | Arquitetura da tese |
| 2026-07-21 | Usar BibTeX com `abntex2cite` na fase inicial | Preserva compatibilidade com o template e reduz risco de migração imediata | Bibliografia central em um arquivo `.bib` | Sim | `bibliografia/referencias.bib` |
| 2026-07-21 | Manter PDFs de referência e dados brutos fora do GitHub | Reduz peso, duplicação, risco de copyright e exposição de dados | Inventário registra localização e função de cada fonte | Sim, por exceção documentada | `.gitignore`; inventário |
| 2026-07-21 | Adotar 3 cm nas margens superior/esquerda e 2 cm nas inferior/direita | Atualizar o template para as diretrizes da versão digital | Modificação em `fambthesis.sty` | Sim | Configuração LaTeX |
| 2026-07-21 | Meta operacional: versão integral defensável em setembro de 2026 | Viabilizar depósito e defesa a partir de outubro, se necessário | Prioridade em consolidação e escrita, não novos braços | Sim | Cronograma |
| 2026-07-23 | Preservar o artigo submetido como fonte canônica do Capítulo 5 | O manuscrito contém as equações, nomenclaturas, resultados e interpretações mais recentes | Divergências com a monografia ou possíveis inconsistências técnicas permanecem sinalizadas, sem correção silenciosa durante a migração | Sim, após conferência dos scripts e correção coordenada | Manuscrito CARBPOL-D-26-04285; mapa de migração do Capítulo 5 |
| 2026-07-23 | Distribuir os resultados completos do SI entre corpo e apêndice | A tese deve expor os dados experimentais que originaram os parâmetros sem interromper a narrativa com todas as verificações confirmatórias | Curvas completas essenciais entram antes das figuras sintéticas; Raman complementar e radares completos ficam no Apêndice A | Sim | Capítulo 5; material suplementar CARBPOL-D-26-04285; Apêndice A |
| 2026-07-23 | Adotar 36 h de armazenamento antes dos ensaios mecânicos e desvio-padrão nas barras | Confirmações fornecidas pelo autor após comparação entre artigo e monografia | Resolve VERIFY-C05-03 e VERIFY-C05-05 no texto e no mapa de migração | Sim, mediante nova evidência experimental | Capítulo 5; mapa de migração |

## Como registrar novas decisões

Uma decisão deve entrar aqui quando alterar escopo, interpretação, estrutura, método, prioridade ou documentação. Correções editoriais rotineiras não precisam ser registradas.
