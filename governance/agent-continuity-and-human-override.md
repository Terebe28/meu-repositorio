# Continuidade dos agentes e autoridade humana

> Diretriz proposta para reduzir dependência de qualquer agente, fornecedor ou sessão. Não altera configuração, credenciais, roteamento ou execução do Hermes.

## Princípios

1. A informação corporativa pertence à organização, não a um agente.
2. Decisões, fontes e evidências importantes devem estar em repositórios autorizados e legíveis por humanos.
3. Nenhum agente pode aprovar a própria mudança de autoridade, acesso ou escopo.
4. Falha, expiração de token ou indisponibilidade de agente não deve causar perda da fonte original.
5. A retomada deve ser feita por responsável humano autorizado, com trilha de auditoria.

## Registro mínimo por processo crítico

| Campo | Registro |
|---|---|
| Processo / finalidade | |
| Proprietário humano | |
| Aprovador humano | |
| Agente(s) autorizado(s) | |
| Ferramentas e escopo permitido | |
| Fonte oficial da informação | |
| Local de evidências | |
| Procedimento manual alternativo | |
| Dependências e limites conhecidos | |
| Condição de interrupção | |
| Procedimento de retomada | |
| Data da última validação | |

## Modos de continuidade

- **Normal:** agente opera somente dentro do escopo aprovado; decisões relevantes ficam registradas.
- **Degradado:** agente ou integração indisponível; suspender ações dependentes e usar procedimento manual aprovado.
- **Bloqueado:** suspeita de exposição, corrupção, acesso indevido ou estado inconsistente; interromper ações e escalar ao responsável humano.
- **Recuperação:** responsável humano verifica estado, evidências e integridade antes de autorizar retomada.

## Teste de continuidade proposto

- [ ] Processo pode ser explicado sem depender do histórico privado de um agente.
- [ ] Fonte oficial e evidências estão acessíveis a pessoas autorizadas.
- [ ] Um substituto humano foi identificado.
- [ ] Procedimento manual foi documentado.
- [ ] Permissões e credenciais são geridas fora dos documentos versionados.
- [ ] Retomada exige validação humana e registro.

## Aprovação

- Proprietário:
- Responsável por segurança:
- Aprovador:
- Escopo aprovado:
- Data:
- Próxima revisão:

**Limite:** este documento não autoriza reiniciar agentes, renovar tokens, alterar modelos, mudar roteamento, acessar dados ou executar reparos no Hermes.
