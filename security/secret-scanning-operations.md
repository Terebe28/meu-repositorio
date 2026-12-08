# Operação de varredura de segredos — Tier 1

## Estado

O script `scripts/tier1_preflight.py` é uma verificação leve de higiene para
arquivos rastreados no checkout atual. Ele não examina o histórico Git completo,
objetos inacessíveis, artefatos, variáveis de ambiente, segredos em binários ou
todos os formatos de credenciais.

## Controles mínimos antes de declarar cobertura

- Selecionar um scanner dedicado aprovado pelo proprietário do repositório.
- Confirmar escopo: branch padrão, branches ativas, histórico, pull requests e
  caminhos de arquivos aplicáveis.
- Habilitar alertas e, quando disponível, proteção contra push após aprovação.
- Definir responsáveis por triagem, revogação e comunicação.
- Testar com fixtures sintéticas não utilizáveis como credenciais reais.
- Registrar data, escopo, versão/configuração, resultado e limitações.
- Nunca copiar valores detectados para issues, logs ou relatórios.

## Resposta a possível exposição

1. Tratar o achado como incidente até triagem.
2. Restringir divulgação e preservar evidências em local aprovado.
3. Revogar/rotacionar a credencial na origem; remover o texto do branch não
   invalida credenciais já expostas.
4. Avaliar histórico, forks, logs e serviços consumidores.
5. Registrar decisão, responsável, prazo e validação pós-correção.

## Critério de aceite

Somente marcar PASS quando o scanner estiver habilitado no repositório correto,
com escopo documentado, resultado verificável, responsáveis e fluxo de resposta
testado. A ausência de alertas não prova ausência absoluta de segredos.

## Estado atual deste repositório

PENDING — o preflight local não substitui secret scanning dedicado. A habilitação
de recursos de segurança no GitHub exige verificação de elegibilidade/plano e
aprovação do proprietário; este documento não habilita configurações.
