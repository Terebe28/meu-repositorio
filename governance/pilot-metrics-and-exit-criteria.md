# Métricas e critérios de saída do piloto

> Proposta para aprovação antes de qualquer execução. Definir valores-alvo com o proprietário e o aprovador; não presumir limites universais.

## Métricas

| Dimensão | Como medir | Meta aprovada | Evidência | Estado |
|---|---|---|---|---|
| Integridade | Itens esperados versus itens validados; divergências | Pendente | Relatório de reconciliação | PENDING |
| Completude | Itens obrigatórios presentes | Pendente | Checklist de amostragem/total | PENDING |
| Permissões | Acessos concedidos versus lista aprovada | Zero acesso não autorizado | Revisão de acesso | PENDING |
| Rastreabilidade | Itens com fonte, proprietário e data | Pendente | Inventário atualizado | PENDING |
| Recuperabilidade | Teste de reversão em ambiente/escopo autorizado | Pendente | Evidência do teste | PENDING |
| Exposição | Segredos/dados pessoais encontrados no destino | Zero exposição não autorizada | Verificação aprovada | PENDING |
| Operabilidade | Responsável consegue repetir o procedimento documentado | Pendente | Registro de validação | PENDING |

## Critérios de saída

- **PASS:** todas as metas aprovadas foram atingidas, evidências revisadas e aprovador registrou aceite.
- **FAIL:** qualquer meta crítica não atingida, exposição não autorizada ou integridade comprometida.
- **BLOCKED:** metas, responsáveis, evidências ou autorização ainda pendentes.
- **READY FOR APPROVAL:** preparação concluída; aguarda decisão formal. Não autoriza execução.

## Registro da decisão

- ID do piloto:
- Proprietário:
- Responsável pela medição:
- Aprovador:
- Metas aprovadas e data:
- Resultado:
- Evidências (links internos autorizados, sem dados sensíveis):
- Desvios e ações:
- Decisão e data:

## Regra

Não iniciar, ampliar ou repetir o piloto com base apenas em métricas propostas. A execução exige autorização explícita, escopo delimitado e plano de reversão aprovado.
