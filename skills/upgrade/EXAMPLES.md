# UPGRADE — exemplos de ciclos

Este documento demonstra como registrar ciclos sem confundir documentação, execução local e aprovação humana.

## Exemplo A — governança

| ID | Ação | Impacto | Status |
|---|---|---|---|
| T1-01 | Conferir o estado do PR de governança | Evita decisões com base em estado desatualizado | EXECUTADO |
| T1-02 | Verificar o resultado do CI no HEAD atual | Confirma o gate automatizado para o commit exato | EXECUTADO |
| T1-03 | Revisar alterações e arquivos sensíveis | Reduz risco de exposição | EM ANDAMENTO |
| T1-04 | Confirmar responsáveis e aprovadores | Estabelece accountability | AGUARDANDO OK |
| T1-05 | Definir critério de aceite do piloto | Impede avanço sem evidência | FILA EXTERNA |
| T1-06 | Registrar decisões pendentes | Mantém trilha de auditoria | EXECUTADO |
| T1-07 | Validar proteção da branch padrão | Reduz risco de alteração não revisada | AGUARDANDO OK |
| T1-08 | Confirmar política de backup e recuperação | Melhora resiliência | FILA EXTERNA |
| T1-09 | Validar scanner dedicado de segredos | Complementa verificações leves | AGUARDANDO OK |
| T1-10 | Autorizar ou rejeitar merge | Preserva controle humano | AGUARDANDO OK |
| T2-01 | Manter inventário de informação | Melhora classificação e rastreabilidade | EM ANDAMENTO |
| T2-02 | Revisar templates de decisão | Padroniza registros | EXECUTADO |
| T2-03 | Documentar operação do scanner | Explicita limites e resposta | EXECUTADO |
| T2-04 | Definir rotina de revisão | Evita documentação obsoleta | FILA EXTERNA |
| T2-05 | Registrar dependências externas | Expõe bloqueios | EXECUTADO |
| T3-01 | Melhorar apresentação do relatório | Facilita leitura executiva | FILA EXTERNA |
| T3-02 | Criar exemplos de preenchimento | Reduz ambiguidade operacional | EXECUTADO |
| T3-03 | Revisar nomenclatura e consistência | Reduz atrito de manutenção | FILA EXTERNA |

## Exemplo B — integração de uma skill no agente local

A skill pode estar versionada no GitHub sem estar instalada ou carregada pelo agente local.

- EXECUTADO: arquivo da skill existe no repositório e foi recuperado para conferência.
- FILA EXTERNA: operador local precisa instalar a skill no diretório reconhecido pelo agente.
- AGUARDANDO OK: executar teste controlado de carregamento, sem conceder permissões adicionais.
- Evidência mínima: caminho de instalação, versão/commit, confirmação de leitura pelo agente e resultado de um teste não destrutivo.

## Exemplo C — segurança

Um workflow de preflight bem-sucedido não prova ausência de todos os segredos.

- EXECUTADO: registrar o escopo real do preflight e seus limites.
- EM ANDAMENTO: revisar os resultados automatizados no commit atual.
- AGUARDANDO OK: habilitar um scanner dedicado ou contratar uma solução, conforme plano e política do repositório.
- Regra: nunca inserir valores de credenciais em relatórios, comentários ou exemplos.

## Encerramento obrigatório

Ao final de cada ciclo, separar:
1. Avanços executados, com evidência verificável.
2. Itens em andamento e validações ainda abertas.
3. Dependências externas e aprovações necessárias.
4. Próximo bloco recomendado.

Não declarar instalação, aprovação, proteção de branch, ausência de segredos ou prontidão de piloto sem evidência específica.
