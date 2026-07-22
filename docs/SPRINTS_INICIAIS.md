# Sete sprints iniciais do FAMBThesisPNK

| Sprint | Entrega | Estado em 2026-07-21 |
|---|---|---|
| 1 | Criar a base independente do projeto | Concluída localmente; GitHub deliberadamente adiado |
| 2 | Limpar e atualizar o template LaTeX | Concluída; identidade residual da Unifor removida |
| 3 | Criar os nove capítulos e subseções planejadas | Concluída |
| 4 | Criar pendências, decisões e inventário de fontes | Concluída |
| 5 | Configurar bibliografia, build, limpeza e verificação | Concluída; validação local registrada no relatório de entrega |
| 6 | Gerar uma versão para revisão de arquitetura | Concluída tecnicamente; revisão científica/visual por Petrus pendente |
| 7 | Iniciar a migração do braço St:Car | Iniciada com esqueleto detalhado e fonte canônica definida; migração textual é a próxima etapa |

## Condição para encerrar este ciclo

1. O ZIP abre preservando a estrutura.
2. `latexmk -pdf main.tex` gera `build/main.pdf`.
3. O PDF mostra capa, elementos pré-textuais, sumário, nove capítulos e referências.
4. O verificador não identifica inputs ausentes, labels duplicados ou chaves BibTeX duplicadas.
5. O usuário aprova a arquitetura antes da migração extensa de conteúdo.

