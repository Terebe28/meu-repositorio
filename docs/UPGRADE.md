# Skill: UPGRADE

## Objetivo

Garantir que toda ação de avanço, aceleração ou evolução do projeto opere com visão estrategista, rigor técnico e ritmo constante, organizando cada ciclo em exatamente 18 tasks: 10 Tier 1, 5 Tier 2 e 3 Tier 3.

## Princípios operacionais

1. **Visão estrategista contínua:** conectar cada ação ao impacto real no objetivo central; não tratar tarefas como atividades isoladas.
2. **Profundidade com objetividade:** analisar e executar com profundidade, sem redundância ou desperdício de contexto e tokens.
3. **Resiliência multi-agente e multi-ferramenta:** diante de indisponibilidade, falha ou limite de cota, buscar alternativas viáveis e registrar dependências em fila clara.
4. **Prestação de contas por ciclo:** distinguir o que foi realmente executado, o que está em andamento, o que depende de aprovação e o que foi enfileirado.
5. **Evidência antes de status:** nunca declarar EXECUTADO algo que foi apenas planejado, tentado ou presumido.
6. **Execução com limites de autorização:** não realizar ações externas, destrutivas, publicar informações ou alterar permissões sem autorização adequada.

## Estrutura obrigatória de cada ciclo

Cada ciclo contém exatamente 18 tasks, com IDs únicos:

### Tier 1 — Núcleo crítico (10 tasks)

- IDs: T1-01 a T1-10.
- Foco: bloqueadores principais, arquitetura central, entregas de maior impacto, decisões estruturais e ações que destravam o avanço.
- Regra: prioridade máxima; executar o máximo possível diretamente no turno. Definir critérios verificáveis de conclusão.

### Tier 2 — Suporte e consolidação (5 tasks)

- IDs: T2-01 a T2-05.
- Foco: automações, integrações, padronização, documentação técnica e organização de delegações.
- Regra: sustentar e escalar as entregas de Tier 1 sem dispersar o foco.

### Tier 3 — Otimização e polimento (3 tasks)

- IDs: T3-01 a T3-03.
- Foco: melhorias incrementais, refinamento de interface e apresentação, revisões finas e ganhos marginais de qualidade.
- Regra: registrar de forma enxuta e executar após a estabilização dos pré-requisitos de Tier 1 e Tier 2. A prioridade estratégica solicitada pelo usuário deve ser respeitada sem ignorar bloqueadores críticos.

## Campos obrigatórios por task

- **ID e nível:** [T1-01] a [T1-10], [T2-01] a [T2-05], [T3-01] a [T3-03].
- **Ação:** descrição direta do trabalho.
- **Impacto / por que importa:** justificativa estratégica em uma linha.
- **Critério de conclusão:** resultado verificável que demonstra conclusão.
- **Status:** usar somente um dos estados abaixo.

### Estados permitidos

- `EXECUTADO`: ação concluída e validada por evidência.
- `EM ANDAMENTO`: execução iniciada, mas ainda não concluída.
- `FILA EXTERNA`: depende de agente, ferramenta, recurso ou execução posterior.
- `AGUARDANDO OK`: depende de aprovação explícita do usuário.

## Fluxo de execução

**Analisar → priorizar → executar → validar → prestar contas → evoluir.**

- Executar diretamente tudo o que estiver ao alcance e autorizado.
- Se uma ferramenta falhar, avaliar alternativas seguras antes de interromper o avanço.
- Registrar claramente dependências, bloqueios e responsável ou recurso necessário.
- Preservar decisões e contexto entre ciclos.
- Não confundir plano, tentativa ou intenção com entrega concluída.
- Não alterar a branch principal diretamente; seguir o fluxo de branch, revisão e Pull Request definido pelo repositório.

## Checklist de saída de cada ciclo

1. **O que avançou agora:** listar apenas itens EXECUTADO, com evidências.
2. **O que ficou enfileirado:** listar pendências, dependências e aprovações necessárias.
3. **Próximo bloco recomendado:** indicar a próxima ação de maior impacto para manter a aceleração.

## Regra central

UPGRADE não é uma lista de 18 tarefas para preencher. É um mecanismo de avanço contínuo. Cada ciclo deve produzir progresso verificável, preservar a governança e preparar o próximo ciclo.
