# Rubrica para seleção do piloto de baixo risco

> Comparar candidatos usando apenas metadados não sensíveis. Esta rubrica seleciona um candidato para avaliação; não autoriza acesso, cópia ou migração.

## Critérios de elegibilidade obrigatórios

Um candidato só pode avançar se:
- o proprietário da informação for conhecido e estiver disposto a participar;
- a finalidade e o benefício esperado forem claros;
- não exigir dados pessoais, credenciais, segredos ou informação restrita;
- a fonte e o destino pretendido forem identificáveis;
- houver forma segura de validar integridade e reverter;
- existir aprovador competente para a decisão.

Qualquer resposta negativa ou pendente significa **INELIGÍVEL / BLOCKED**.

## Comparação de candidatos

| ID não sensível | Benefício esperado | Sensibilidade preliminar | Proprietário confirmado? | Fonte/destino conhecidos? | Reversível? | Elegível? |
|---|---|---|---|---|---|---|
| Candidato A | | PENDING | Não | Não | PENDING | BLOCKED |
| Candidato B | | PENDING | Não | Não | PENDING | BLOCKED |
| Candidato C | | PENDING | Não | Não | PENDING | BLOCKED |

## Critérios de preferência entre elegíveis

1. Menor sensibilidade e menor impacto em caso de falha.
2. Escopo pequeno, delimitado e facilmente verificável.
3. Proprietário acessível e capacidade de validar o resultado.
4. Fonte original preservada e reversão testável.
5. Benefício claro sem dependências operacionais críticas.

## Decisão de seleção

- Candidato escolhido:
- Motivo:
- Candidatos descartados e motivo:
- Proprietário:
- Aprovador:
- Escopo exato:
- Data:
- Estado: BLOCKED / SELECTED FOR APPROVAL / APPROVED

**Regra:** seleção não é autorização de execução. A autorização específica deve ser registrada separadamente no checklist de prontidão do piloto.
