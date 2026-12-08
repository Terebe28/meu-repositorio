# Gestão de mudanças

## Objetivo

Fazer com que alterações em políticas, documentação e configurações sejam compreensíveis, revisáveis e rastreáveis.

## Fluxo padrão

1. Abrir branch específica.
2. Descrever contexto, objetivo e escopo.
3. Identificar domínios e responsáveis impactados.
4. Abrir Pull Request com riscos, validações e plano de reversão.
5. Obter as aprovações exigidas.
6. Executar verificações automatizadas aplicáveis.
7. Incorporar a mudança e manter o histórico.

## Regras para a branch principal

A branch padrão deve receber mudanças por Pull Request. Recomenda-se configurar proteção ou ruleset exigindo revisão, verificações aplicáveis e resolução de conversas, além de bloquear force push e exclusão da branch.

**Estado verificado na preparação:** a branch `master` estava sem proteção. A configuração ainda não foi alterada e deve ser tratada como uma ação administrativa separada, após confirmar os requisitos de aprovação e CI.

## Tipos de mudança

- Editorial: correções sem impacto de política.
- Operacional: alteração de procedimento ou responsabilidade.
- Controle: alteração de acesso, segurança ou auditoria.
- Estrutural: mudança de arquitetura, integração ou destino de informação.

Mudanças de controle e estruturais exigem avaliação explícita de impacto e aprovação dos responsáveis.
