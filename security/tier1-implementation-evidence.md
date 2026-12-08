# Registro de implementação e evidências TIER 1

> Painel de controle. Preencher somente com evidências verificáveis. Documento criado não equivale a controle implantado.

| Controle | Estado observado | Evidência exigida para PASS | Responsável | Aprovador |
|---|---|---|---|---|
| Proteção de branch principal | FAIL — `master` sem proteção | Configuração efetiva e teste de bloqueio | Pendente | Pendente |
| CI de pull request | PENDING — workflow proposto no PR | Execução real do workflow com resultado verde | Pendente | Pendente |
| Secret scanning | PENDING | Ferramenta aprovada, escopo e resultado | Pendente | Pendente |
| MFA e identidades | PENDING | Inventário e revisão de acessos | Pendente | Pendente |
| Canal de incidentes | PENDING | Canal privado testado e responsáveis | Pendente | Pendente |
| Backup | PENDING | Política aprovada e restauração testada | Pendente | Pendente |
| Auditoria | PENDING | Fonte, retenção, acesso e revisão | Pendente | Pendente |
| Limites de agentes | PENDING | Matriz de autorização aprovada e testada | Pendente | Pendente |
| Ciclo de vida dos dados | PENDING | Retenção e descarte aprovados | Pendente | Pendente |
| Gates de liberação | PENDING | Revisões, checks e autorização documentados | Pendente | Pendente |

## Estados permitidos

- **NOT STARTED:** não há implementação.
- **IN PROGRESS:** execução iniciada, sem evidência suficiente.
- **PASS:** controle aplicado e testado com evidência.
- **FAIL:** controle ausente ou teste falhou.
- **ACCEPTED RISK:** exceção aprovada por autoridade competente, com prazo e mitigação.
- **BLOCKED:** depende de decisão, acesso ou recurso.

## Regras de evidência

- Registrar data/hora, identidade, escopo, resultado e referência.
- Não armazenar tokens, dados pessoais ou conteúdo restrito neste repositório.
- Evidência sensível deve ficar em local restrito aprovado.
- Revalidar após mudanças de plano, permissões, branch ou fluxo.

## Regra de saída

TIER 1 só pode ser declarado concluído quando todos os controles críticos estiverem em PASS ou houver risco residual explicitamente aceito pelo aprovador competente. Itens BLOCKED não contam como PASS.
