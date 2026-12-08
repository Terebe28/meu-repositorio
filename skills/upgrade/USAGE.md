# Como usar a skill UPGRADE

## Ativação

Solicite ao agente: `UPGRADE`.

A ativação inicia um ciclo de trabalho com exatamente 18 itens:
- 10 tarefas Tier 1;
- 5 tarefas Tier 2;
- 3 tarefas Tier 3.

## Contrato de execução

1. Ler o estado atual do projeto e as evidências existentes antes de repetir diagnósticos.
2. Ordenar tarefas por risco, impacto, dependências e reversibilidade.
3. Executar imediatamente ações seguras para as quais exista ferramenta e autorização.
4. Separar tarefas que dependem de ambiente local, agente externo ou decisão humana.
5. Para cada tarefa, registrar ID, ação, impacto, status e evidência/critério de aceite.
6. Fechar o ciclo com executado, em andamento, fila externa, aprovações e próximo bloco.

## Vocabulário de status

- `EXECUTADO`: resultado concluído e verificável.
- `EM ANDAMENTO`: iniciado, ainda sem critério de aceite satisfeito.
- `FILA EXTERNA`: depende de agente, pessoa ou ambiente não acessível.
- `AGUARDANDO OK`: depende de aprovação explícita.

## Limites

A skill não concede permissões, não autoriza migrações, não instala ferramentas,
não opera máquinas locais e não aprova/mescla alterações por conta própria.
A disponibilidade do arquivo no GitHub não significa que esteja instalado ou
carregado no Hermes. A instalação deve seguir o mecanismo oficial do ambiente
e ser confirmada por um teste de carregamento.

## Critério de sucesso da ativação

A ativação só é considerada operacional no agente-alvo quando:
1. o arquivo estiver no caminho de skills reconhecido pelo agente;
2. o agente confirmar o carregamento sem erro;
3. um ciclo de teste produzir os 18 IDs e respeitar os limites de autoridade.
