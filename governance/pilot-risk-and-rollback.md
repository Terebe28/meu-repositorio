# Critérios de risco, interrupção e reversão do piloto

> Modelo de avaliação. Deve ser preenchido e aprovado para o piloto específico; não é autorização para alterar sistemas ou dados.

## Riscos a avaliar

| Risco | Pergunta de controle | Evidência necessária | Estado |
|---|---|---|---|
| Classificação incorreta | O conteúdo foi classificado pelo proprietário competente? | Aprovação registrada | PENDING |
| Acesso excessivo | Cada identidade tem apenas o acesso necessário? | Matriz de acesso aprovada | PENDING |
| Perda ou corrupção | Existe cópia recuperável e verificação de integridade? | Plano e evidência de recuperação | PENDING |
| Duplicidade/desatualização | Como conflitos e versões serão identificados? | Regra de reconciliação | PENDING |
| Dependência de agente | O processo pode ser mantido sem um agente específico? | Procedimento e substituto | PENDING |
| Exposição de segredo/dado pessoal | Como a presença de conteúdo restrito será detectada e tratada? | Verificação autorizada | PENDING |

## Condições obrigatórias de interrupção

Interromper e manter o piloto bloqueado se ocorrer:
- acesso não aprovado ou exposição de informação;
- divergência de integridade sem explicação;
- origem, destino ou proprietário não confirmados;
- ausência de evidência de recuperação;
- comportamento operacional fora do escopo autorizado.

## Plano de reversão — preencher antes da aprovação

- Gatilho para reverter:
- Quem pode autorizar a reversão:
- Quem executaria:
- Estado conhecido a preservar:
- Procedimento validado:
- Prazo/limite de recuperação aprovado:
- Como verificar o retorno ao estado anterior:
- Evidência e local autorizado de registro:
- Comunicação aos afetados:

## Aceite

- Proprietário da informação:
- Responsável operacional:
- Aprovador independente:
- Data:
- Escopo exato:
- Resultado do teste de recuperação:

**Regra:** não excluir, sobrescrever, migrar ou alterar a fonte original durante o piloto sem autorização específica e evidência de recuperação validada.
