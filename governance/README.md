# Governança da informação

## Objetivo

Definir como o conhecimento corporativo é classificado, atribuído, armazenado, revisado e mantido.

## Princípios

1. Toda informação relevante deve ter um proprietário responsável.
2. Cada conteúdo deve ter um destino oficial identificado.
3. O acesso deve seguir o princípio do menor privilégio.
4. Mudanças relevantes devem ser rastreáveis e revisáveis.
5. Exceções devem ter justificativa, aprovador, prazo e revisão.
6. O repositório deve conter apenas informação autorizada para seu nível de acesso.

## Fontes e destinos

| Tipo de conteúdo | Destino preferencial | Observação |
|---|---|---|
| Código, documentação técnica versionada, issues e PRs | GitHub | Usar revisão e histórico |
| Documentos colaborativos, planilhas e atas | Drive ou plataforma aprovada | Manter proprietário e permissões |
| Credenciais e segredos | Cofre de segredos aprovado | Nunca versionar no Git |
| Evidências detalhadas de auditoria | Armazenamento restrito aprovado | Publicar aqui apenas referências aprovadas |

A classificação e o destino de cada conjunto de dados precisam ser confirmados pelo respectivo proprietário antes de qualquer migração.

## Processo de inventário e migração

1. Inventariar metadados sem expor conteúdo sensível.
2. Identificar proprietário, classificação, destino e dependências.
3. Marcar itens sem proprietário ou destino como bloqueados.
4. Registrar e aprovar exceções.
5. Migrar em lotes pequenos, com validação e plano de reversão.
6. Confirmar integridade, permissões e recuperação após cada lote.

## Exceções

Use [o modelo de solicitação de exceção](../templates/exception-request.md). Uma exceção não deve ser aplicada sem aprovação do responsável competente e prazo de revisão.
