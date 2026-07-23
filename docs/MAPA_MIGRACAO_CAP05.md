# Mapa de migração do Capítulo 5

## Objetivo

Transformar o manuscrito submetido `CARBPOL-D-26-04285` em um capítulo
autocontido da tese, organizado pela relação
**estrutura--topologia--desempenho**. A migração não deve ser uma tradução
linear do artigo: métodos, resultados e discussão permanecem rastreáveis à
fonte submetida, enquanto o racional inicial, a integração final e a transição
para os modelos celulares devem responder ao fio condutor da tese.

## Hierarquia das fontes

1. `Files_Submission(1).zip/Main_Text.docx`: fonte científica canônica da
   versão submetida em 2026.
2. `Files_Submission(1).zip/Supplementary_Content.pdf`: fonte dos detalhes de
   screening, curvas completas, análises Raman complementares e funções de
   desejabilidade.
3. `Files_Submission(1).zip/Figures/Figure-1.png` a `Figure-9.png`: figuras
   finais do manuscrito.
4. `Monografia EQ - Petrus N Kirsten(2).pdf`: fonte histórica para recuperar
   decisões metodológicas, conferir a evolução da análise e identificar
   divergências.
5. Dados brutos, scripts e caderno experimental: fontes de verificação quando
   houver uma possível inconsistência técnica. Durante a migração, a versão do
   artigo submetido deve ser preservada; qualquer alteração posterior precisa
   ser registrada e aplicada de forma consistente ao manuscrito e à tese.

## Mapa seção original → seção da tese

| Origem | Destino no Capítulo 5 | Estratégia |
|---|---|---|
| Introdução do manuscrito | Racional, hipótese específica e desenho do estudo | Condensar a revisão geral; explicitar a pergunta sobre arquitetura da carragenana e modulação por Ca²⁺ |
| Seção 2.1 | Materiais e nomenclatura | Migrar fornecedores, especificações, composição e nomenclatura; manter St como 10% m/m e Car como 1% m/m nas formulações principais |
| Seção 2.2 + Figuras S4.1/S4.2 | Preparação e screening | Descrever 5% versus 10% St, teste de inversão, extrusão e seleção de 0, 7, 14 e 21 mM CaCl₂ |
| Seção 2.3 + Figura 1a | Reologia orientada à aplicação | Manter o protocolo sequencial de seis etapas e os quatro descritores: estado inicial, ruptura, fluxo e recuperação |
| Seção 2.4 + Figura 1b | Compressão oscilatória, carregamento cíclico e falha | Manter 30 ciclos a 7% e 0,5 Hz, seguidos de compressão até 100% de deformação |
| Seção 2.5 | Espectroscopia e imageamento Raman | Migrar aquisição, pré-processamento, bandas, mapas e descritores topológicos |
| Seção 2.6 + Seção S14 | Análises multivariadas e desejabilidade | Separar modelos reológicos/mecânicos das funções de desejabilidade; enfatizar uso comparativo, não clínico |
| Seções 3 e 3.1 | Formação, estabilidade e estado viscoelástico inicial | Integrar screening, tabela de formulações, G'₀ e n' |
| Seções 3.2 e 3.3 | Fluxo e resposta durante a injeção simulada | Integrar decaimento de tensão e Herschel--Bulkley sem apresentar parâmetros como medidas independentes |
| Seção 3.4 | Recuperação estrutural e viscoelástica | Manter comparação pré/pós-cisalhamento e recuperação máxima de aproximadamente 91% para St+iCar sem Ca²⁺ |
| Seções 3.5 e 3.6 | Resposta a carregamento cíclico e falha | Conectar retenção de tensão, degradação cíclica, módulo aparente, deformação na ruptura e morfologia de falha |
| Seção 3.7 + S10--S13 | Organização molecular, PCA e topologia | Tratar composição como fonte principal de variância e Ca²⁺ como modulador secundário; relacionar compartimentalização/co-localização à falha |
| Seção 3.8 + S14 | Integração estrutura--topologia--desempenho | Usar desejabilidade para comparar compromissos funcionais, sem declarar adequação clínica |
| Conclusão do manuscrito | Conclusão parcial e transição | Responder à hipótese específica e limitar a passagem aos ensaios celulares: as soluções de Car testam contribuição bioquímica, não validam diretamente as blendas |

## Figuras principais

| Figura do artigo | Destino | Função narrativa |
|---|---|---|
| Figura 1 | Métodos | Mostrar a sequência de deformações reológicas e mecânicas |
| Figura 2 | Formação/estado inicial | Definir rigidez e dependência de frequência antes do cisalhamento |
| Figura 3 | Fluxo/injeção | Quantificar resistência inicial, cinética de ruptura e tensão residual |
| Figura 4 | Fluxo/injeção | Quantificar tensão de escoamento, consistência e pseudoplasticidade |
| Figura 5 | Recuperação | Comparar G'₀ pré/pós e ilustrar mecanismos de reorganização |
| Figura 6 | Carregamento cíclico | Comparar resistência inicial, escala de degradação e tensão residual |
| Figura 7 | Falha | Comparar rigidez aparente, deformabilidade e morfologias de ruptura |
| Figura 8 | Raman/topologia | Relacionar tamanho, circularidade, fragmentação e interpenetração de domínios |
| Figura 9 | Integração | Mostrar o compromisso multivariado entre requisitos concorrentes |

As figuras suplementares foram distribuídas em duas camadas. O corpo do
capítulo contém o screening qualitativo e reológico, as curvas completas das
varreduras de frequência, da tixotropia, do escoamento e da compressão
cíclica, as fotografias originais após a falha, os espectros Raman completos e
a PCA. O Apêndice~A reúne espectros dos precursores, análise Raman univariada,
classificação pixel a pixel, mapas de intensidade total, funções de
desejabilidade e o conjunto completo dos radares. Essa distribuição preserva
a sequência dado experimental--parâmetro extraído--interpretação sem
transformar o corpo principal em catálogo de verificações confirmatórias.

## Divergências que exigem verificação

### VERIFY-C05-01 — modelo de decaimento sob cisalhamento

- A monografia apresenta
  \(\tau(t)=\tau_e+(\tau_0-\tau_e)\exp(-t/\lambda)\), com \(\lambda\) em
  segundos.
- O manuscrito apresenta
  \(\tau(t)=\tau_e+(\tau_0-\tau_e)\exp(-tT)\), mas continua descrevendo
  \(T\) como constante de tempo e a Figura 3 o expressa em segundos.
- A forma dimensionalmente coerente parece ser \(\exp(-t/T)\), mas essa
  inferência não deve substituir silenciosamente a versão submetida.
- **Decisão de migração:** manter \(\exp(-tT)\), conforme o artigo, e conferir
  o script final antes de qualquer correção conjunta de símbolo, equação,
  legenda e unidade.

### VERIFY-C05-02 — modelo de degradação na compressão cíclica

- O manuscrito apresenta
  \(\sigma(N)=\sigma_e+(\sigma_0-\sigma_e)\exp(-N\lambda)\).
- A Figura 6 apresenta \(\lambda\) em ciclos, com valores aproximadamente
  entre 2 e 15 ciclos.
- Se \(\lambda\) representa uma escala característica em ciclos, a forma
  dimensionalmente coerente é \(\exp(-N/\lambda)\); se representa uma taxa,
  a unidade deveria ser ciclo\(^{-1}\) e os valores não seriam compatíveis
  com o gráfico.
- **Decisão de migração:** manter \(\exp(-N\lambda)\), conforme o artigo, e
  conferir o script final antes de qualquer correção conjunta da equação, da
  definição e da unidade.

### VERIFY-C05-03 — tempo de armazenamento antes do ensaio mecânico

- A Seção 2.1 do manuscrito registra 36 h para os ensaios mecânicos.
- A Seção 2.4 do manuscrito registra 42 h.
- A monografia registra 42 h.
- **Resolução informada pelo autor em 2026-07-23:** o armazenamento mecânico
  foi de 36 h. Esse valor foi adotado no capítulo.

### VERIFY-C05-04 — duração do cisalhamento constante

- O manuscrito final registra 180 s.
- A monografia registra 200 s.
- **Ação:** usar 180 s por ser a versão mais recente, mas conferir o script ou
  método efetivamente executado.

### VERIFY-C05-05 — estatística e apresentação da dispersão

- A monografia descreve média ± erro-padrão, testes t e ANOVA/Tukey.
- O manuscrito descreve média ± desvio-padrão, ao menos três réplicas e
  ANOVA/Tukey.
- **Resolução informada pelo autor em 2026-07-23:** todas as barras das figuras
  finais representam desvio-padrão. A versão submetida foi mantida.

## Conteúdo da monografia que não deve ser migrado automaticamente

- interpretações substituídas pela análise multiescala do manuscrito;
- figuras antigas quando existe versão final no pacote de submissão;
- afirmação genérica de que Ca²⁺ "rompeu" a rede St--Car, pois a versão final
  demonstra resposta dependente da isoforma e da concentração;
- cronograma, atividades do estágio e planos experimentais futuros;
- linguagem que trate os ensaios celulares como validação direta das blendas.

## Critério de conclusão da migração

O item C05-01 estará concluído quando:

1. todas as seções do capítulo estiverem preenchidas;
2. as nove figuras principais estiverem inseridas e citadas no texto;
3. as referências do manuscrito estiverem disponíveis no BibTeX;
4. as cinco divergências acima estiverem resolvidas ou mantidas como
   `TODO/VERIFY` explícitos;
5. o capítulo terminar com uma transição conceitualmente correta para os
   ensaios com carragenanas em solução.
