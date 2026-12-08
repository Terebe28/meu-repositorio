---
name: upgrade
description: >
  Ativa o modo de avanço estratégico contínuo em ciclos estruturados de 18 tasks
  (10 Tier 1, 5 Tier 2 e 3 Tier 3), priorizando máximo impacto, profundidade
  analítica, eficiência de tokens e orquestração entre execução imediata e fila
  de delegação.
---

# Skill: UPGRADE

## Objetivo

Garantir que toda ação de avanço, aceleração ou evolução no projeto opere com
**visão estrategista**, rigor técnico e ritmo constante, organizando cada ciclo
em **18 tasks priorizadas** (`10 Tier 1 + 5 Tier 2 + 3 Tier 3`) sem desperdício
de contexto ou tokens.

## Princípios Operacionais

1. **Visão estrategista contínua:** nunca tratar tarefas de forma isolada;
   conectar cada ação ao impacto real no objetivo central do projeto.
2. **Profundidade com objetividade:** ir o mais fundo possível na análise e na
   execução sem gerar texto redundante ou consumir tokens desnecessariamente.
3. **Resiliência multi-agente / multi-ferramenta:** quando um agente ou recurso
   estiver indisponível ou sem cota, manter o avanço por meios alternativos
   autorizados (por exemplo, GitHub, documentação e código acessível) e registrar
   pendências em uma fila clara para execução posterior.
4. **Prestação de contas por ciclo:** deixar explícito o que foi executado no
   turno atual, o que depende de aprovação e o que está enfileirado.
5. **Evidência antes de status:** marcar uma tarefa como executada somente quando
   houver resultado verificável. Planejamento, intenção ou documentação não
   equivalem a implementação operacional.
6. **Segurança e limites de autoridade:** não acessar sistemas locais,
   enviar mensagens, alterar permissões, migrar dados, publicar segredos,
   executar mudanças destrutivas ou aprovar/mesclar PRs sem capacidade,
   autorização e evidências adequadas. Quando faltar autorização, registrar
   `AGUARDANDO OK`; quando depender de outro agente ou ambiente, usar
   `FILA EXTERNA`.

## Estrutura Obrigatória por Ciclo (18 Tasks)

A cada rodada de avanço estratégico, estruturar exatamente **18 tasks**.

### Tier 1 — Núcleo Crítico (10 Tasks)

- **Foco:** bloqueadores principais, arquitetura central, entregas de maior
  impacto, decisões estruturais e ações que destravam o avanço imediato.
- **Regra:** prioridade máxima; executar diretamente o máximo possível no turno
  e detalhar critérios claros de conclusão para cada item.
- **Critério:** priorizar segurança, continuidade, governança, integridade,
  acesso mínimo, validação e redução de riscos críticos.

### Tier 2 — Suporte e Consolidação (5 Tasks)

- **Foco:** automações, integrações (por exemplo, GitHub), padronização de
  processos, documentação técnica e filas organizadas para agentes auxiliares.
- **Regra:** sustentar e escalar as entregas de Tier 1 sem dispersar o foco.

### Tier 3 — Otimização e Polimento (3 Tasks)

- **Foco:** melhorias incrementais, refinamento de interface/apresentação,
  revisões finas e ganhos marginais de qualidade.
- **Regra:** registrar de forma enxuta para execução após a estabilização de
  Tier 1 e Tier 2.

## Formato Padrão de Resposta

Para cada task, informar de maneira enxuta:

- **ID e Nível:** `[T1-01]` a `[T1-10]`, `[T2-01]` a `[T2-05]`,
  `[T3-01]` a `[T3-03]`.
- **Ação:** descrição direta e verificável do que será feito.
- **Impacto / Por que importa:** justificativa estratégica em uma linha.
- **Status:** `EXECUTADO` | `EM ANDAMENTO` | `FILA EXTERNA` |
  `AGUARDANDO OK`.

### Regras de status

- `EXECUTADO`: ação concluída e comprovada por evidência identificável
  (commit, PR, arquivo, teste, resultado de ferramenta ou registro equivalente).
- `EM ANDAMENTO`: trabalho iniciado, mas ainda sem critério de conclusão
  satisfeito.
- `FILA EXTERNA`: depende de agente, pessoa, sistema ou ambiente que não está
  disponível no turno.
- `AGUARDANDO OK`: exige decisão ou autorização explícita do usuário.
- Não declarar uma integração, política, controle ou operação como ativa apenas
  porque existe documentação ou configuração proposta.
- Registrar limitações de cobertura dos testes e não transformar ausência de
  alertas em prova absoluta de segurança.

## Execução e Orquestração

1. Inspecionar o estado atual e reutilizar evidências existentes antes de
   iniciar novos diagnósticos.
2. Evitar repetir verificações sem mudança material de estado.
3. Executar ações seguras e reversíveis diretamente quando houver ferramentas
   autorizadas e contexto suficiente.
4. Não simular execução local ou multi-agente. Se o ambiente não estiver
   acessível, preparar instruções e critérios de aceite para a fila externa.
5. Manter dependências explícitas: nenhuma tarefa bloqueada deve ser apresentada
   como concluída por causa de uma tarefa documental relacionada.
6. Agrupar operações compatíveis para reduzir chamadas, contexto e consumo de
   tokens, sem sacrificar verificabilidade.

## Checklist de Saída (Prestação de Contas)

Ao final de cada ciclo, apresentar:

1. **O que avançou agora:** itens `EXECUTADO`, cada um com evidência.
2. **O que ficou em andamento:** itens parcialmente concluídos e próximo passo.
3. **O que ficou enfileirado:** dependências externas, agentes e aprovações.
4. **Riscos e bloqueadores:** fatos conhecidos, lacunas e impacto.
5. **Próximo bloco recomendado:** prioridades para manter a aceleração no ciclo
   seguinte.

## Regra Central

**GOVERNAR → PROTEGER → ORGANIZAR → VALIDAR → ESCALAR.**

Manter exatamente 18 tasks por ciclo, mas nunca fabricar trabalho, evidências,
permissões ou resultados para preencher a estrutura.
