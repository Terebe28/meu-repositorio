# Plano de consolidação do repositório

> Plano de revisão. Não fecha PRs/issues, não faz merge e não altera a branch principal.

## Estado observado na auditoria

- `master` contém somente `README.md`.
- PR #2 propõe a estrutura inicial.
- PR #4 contém o inventário e herda os arquivos-base do PR #2.
- PR #5 contém apenas o modelo de decisão.
- PR #7 contém o modelo de decisão e repete arquivos-base.
- PR #9 reúne o pacote operacional, governança, piloto e TIER 1.
- Issues #6 e #8 têm objetivos de piloto semelhantes.

## Estratégia proposta

1. Tratar PR #9 como candidato a pacote consolidado, sujeito a revisão integral.
2. Comparar o conteúdo exclusivo de PR #4 com o modelo de inventário incluído no pacote.
3. Comparar PR #5 e #7 com `templates/decision-record.md` do pacote.
4. Verificar se todo conteúdo útil dos PRs menores está preservado no PR #9.
5. Solicitar revisão humana e checks antes de qualquer merge.
6. Após decisão explícita do proprietário, fechar PRs redundantes com justificativa e referência ao pacote consolidado.
7. Consolidar Issue #6 em Issue #8 somente após confirmar que os critérios e entregáveis estão preservados.
8. Manter histórico e links cruzados; não apagar branches ou evidências.

## Mapa de decisão

| Item | Tratamento proposto | Condição |
|---|---|---|
| PR #2 | Base de governança | Revisão de conteúdo e owners |
| PR #4 | Incorporar conteúdo exclusivo | Conferir inventário |
| PR #5 | Verificar duplicidade | Comparar template |
| PR #7 | Verificar duplicidade | Comparar template e base |
| PR #9 | Pacote candidato principal | Checks e revisão independente |
| Issue #6 | Possível duplicata de #8 | Preservar requisitos exclusivos |
| Issue #8 | Gate único do piloto | Manter bloqueios de execução |

## Critérios para considerar consolidado

- Um único PR de governança claramente designado.
- Um único gate de piloto ativo, com histórico preservado.
- Nenhum documento exclusivo perdido.
- Revisões, checks e decisões registrados.
- Branch principal protegida ou risco compensatório formalmente aceito.

**Bloqueio:** não fechar PRs/issues nem mesclar mudanças automaticamente. A consolidação administrativa exige revisão e autorização do proprietário.
