# Histórico de versões — UPGRADE

Este arquivo registra alterações relevantes na skill. As datas seguem o histórico de commits do repositório.

## 0.1.0 — Primeira versão versionada

- Criado `skills/upgrade/SKILL.md` com o contrato de 18 tarefas por ciclo: 10 Tier 1, 5 Tier 2 e 3 Tier 3.
- Definidos os quatro estados: `EXECUTADO`, `EM ANDAMENTO`, `FILA EXTERNA` e `AGUARDANDO OK`.
- Incluídas regras de evidência, limites de autoridade e encerramento do ciclo.

## 0.2.0 — Uso e segurança operacional

- Adicionado `skills/upgrade/USAGE.md` com ativação, contrato de execução e critérios para considerar a skill operacional no agente-alvo.
- Adicionado `security/secret-scanning-operations.md` para documentar o escopo do preflight, suas limitações e a resposta a incidentes.
- Adicionado `.github/dependabot.yml` para atualizações mensais de GitHub Actions.

## 0.3.0 — Exemplos práticos

- Adicionado `skills/upgrade/EXAMPLES.md` com exemplos de ciclos de governança, integração local e segurança.
- Reforçada a distinção entre documentação versionada, instalação local e carregamento efetivo pelo agente.

## Regras de versionamento

- **MAJOR:** mudança incompatível no contrato de ciclo, nos estados ou nos limites de autoridade.
- **MINOR:** nova capacidade, seção operacional ou fluxo compatível.
- **PATCH:** correção editorial, esclarecimento ou ajuste sem mudança de comportamento.
- Cada nova versão deve apontar para o commit correspondente e ser validada no repositório.
- Uma versão no GitHub não deve ser descrita como instalada no Hermes sem evidência do ambiente local.
