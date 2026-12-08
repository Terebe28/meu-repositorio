# Segundo Cérebro Corporativo com Governança

Este repositório é a base de governança e documentação do **Segundo Cérebro Corporativo**: um sistema para organizar conhecimento, responsabilidades, decisões, mudanças e evidências de forma rastreável.

## Objetivos

- Definir onde cada tipo de informação deve viver e quem é responsável por ela.
- Estabelecer regras de acesso pelo princípio do menor privilégio.
- Tornar mudanças revisáveis e rastreáveis.
- Manter evidências de auditoria sem expor dados sensíveis.
- Integrar o GitHub aos espaços colaborativos externos sem criar cópias desnecessárias.

## Princípios de organização

- **GitHub:** políticas versionadas, documentação técnica, decisões que precisam de histórico, issues, pull requests e automações.
- **Google Drive ou repositório colaborativo aprovado:** documentos de trabalho, planilhas operacionais e materiais que exigem coedição, conforme classificação e permissões.
- **Integrações e terminal:** meios de acesso e automação; não são fontes adicionais de verdade.

Não copie integralmente um Drive compartilhado para este repositório. Não mantenha um clone ativo de Git dentro de uma pasta sincronizada pelo Drive. Antes de migrar qualquer conteúdo, confirme proprietário, destino, classificação, permissões e plano de recuperação.

## Estrutura

- `governance/`: princípios, políticas, responsabilidades e exceções.
- `access-management/`: critérios de acesso, revisão e desligamento.
- `change-management/`: fluxo de mudanças, revisão e aprovação.
- `audit/`: processo e evidências aprovadas de auditoria.
- `templates/`: modelos reutilizáveis.
- `.github/`: modelos e configurações de colaboração.

## Fluxo de contribuição

1. Abra uma branch para a alteração.
2. Descreva objetivo, escopo, impacto e responsável.
3. Abra um Pull Request.
4. Solicite revisão das pessoas responsáveis pelo domínio.
5. Incorpore a mudança somente após aprovação e verificações aplicáveis.

Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e [governance/README.md](governance/README.md).

## Fases de implantação

1. Inventariar os repositórios e fontes de informação.
2. Classificar conteúdo, risco, proprietário e destino.
3. Resolver exceções e definir responsáveis.
4. Migrar em lotes pequenos e revisáveis.
5. Aplicar controles de acesso, revisão e automação.
6. Testar recuperação e revisar acessos periodicamente.

## Segurança

Não publique senhas, tokens, chaves privadas, arquivos `.env`, dados pessoais, dados de clientes ou inventários sensíveis neste repositório. Evidências detalhadas devem permanecer em armazenamento restrito; registre aqui apenas referências e resultados aprovados para compartilhamento.

Consulte [SECURITY.md](SECURITY.md).

## Estado atual

Esta é a estrutura inicial de governança. Responsáveis, equipes, classificações internas, prazos e regras específicas ainda precisam ser confirmados pelos respectivos donos do processo. Nenhuma migração de dados corporativos é autorizada por este documento.
