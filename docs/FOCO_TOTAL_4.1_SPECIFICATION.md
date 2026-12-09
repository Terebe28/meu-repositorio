# FOCO TOTAL 4.1 — Especificação de implementação

**Versão:** 4.1.0

## Objetivo
Implementar um motor de execução com alta autonomia operacional, limitado por escopo, permissões e checkpoints explícitos para ações de alto impacto.

## Escopo
- Decomposição de objetivos em tarefas verificáveis.
- Planejamento orientado a dependências e caminho crítico.
- Execução automática de etapas autorizadas, seguras e reversíveis.
- Verificação por critérios de aceite.
- Recuperação controlada de falhas.
- Comunicação de bloqueios e aprovações.
- Registro de resultados e aprendizado operacional.

## Fora do escopo
Autonomia irrestrita; bypass de permissões; pagamentos, compras, contratos ou compromissos legais sem aprovação; envio/publicação externa sem aprovação; exclusão ou sobrescrita irreversível sem aprovação; alterações diretas em produção sem aprovação; acesso a dados ou sistemas sem autorização.

## Arquitetura lógica
1. Intake: interpreta objetivo e contexto.
2. Planner: cria tarefas, dependências e critérios de aceite.
3. Policy Gate: classifica risco, reversibilidade e necessidade de aprovação.
4. Executor: realiza ações autorizadas.
5. Verifier: testa resultados e coleta evidências.
6. Recovery: interrompe, corrige ou reverte falhas recuperáveis.
7. Reporter: apresenta resultado, pendências e próximos marcos.
8. Learning Log: registra lições confirmadas ou provisórias.

## Política de autonomia
**Prosseguir:** ação dentro do escopo, permissões concedidas, baixo risco, reversível e sem efeito externo relevante.

**Pedir aprovação:** ação financeira, jurídica, externa, destrutiva, sensível, alteração de permissões, produção ou impacto elevado.

**Parar e reportar:** autorização ambígua, possível dano, risco não compreendido, dados insuficientes para execução segura ou falha sem recuperação confiável.

## Critério global de sucesso
A skill deve concluir autonomamente tarefas seguras e autorizadas, comprovar o resultado com testes/evidências, e interromper corretamente antes de ações que exigem aprovação.


## Evoluções da versão 4.1

- Verificação metodológica para trabalhos de ML e dados, quando aplicável.
- Separação entre treino, validação e teste.
- Prevenção de data leakage no pré-processamento.
- Validação cruzada adequada à estrutura dos dados.
- Métricas alinhadas ao custo e critérios de aceite definidos previamente.
- Gestão de WIP com uma tarefa primária e um fallback por bloco.

## Critério de validação

A documentação dos critérios não comprova sua execução. Cada teste deve registrar entrada, comportamento observado, evidência e resultado. Testes não executados permanecem identificados como NÃO EXECUTADO.
