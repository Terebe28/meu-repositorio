# Modelo de inventário e classificação da informação

> Use este modelo para registrar metadados. Não copie conteúdo sensível, dados pessoais, credenciais, caminhos internos restritos ou exportações operacionais para este repositório.

## 1. Identificação do conjunto

- **ID de referência (não sensível):**
- **Nome do conjunto:**
- **Descrição breve:**
- **Área / domínio:**
- **Sistema ou fonte de origem:**
- **Proprietário responsável:**
- **Responsável operacional:**
- **Data do inventário:**
- **Próxima revisão:**

## 2. Classificação e risco

- **Classificação aprovada:** pública / interna / confidencial / restrita
- **Critério ou política aplicada:**
- **Contém dados pessoais?** sim / não / a confirmar
- **Contém dados financeiros, de clientes ou credenciais?** sim / não / a confirmar
- **Risco principal:**
- **Controles necessários:**

Se a classificação ou a presença de dados sensíveis não puder ser confirmada, marque o item como **BLOQUEADO**. Não faça upload do conteúdo para esclarecer a dúvida.

## 3. Destino oficial

- **Destino aprovado:** GitHub / Drive corporativo / sistema de origem / cofre de segredos / armazenamento restrito / outro aprovado
- **Justificativa do destino:**
- **Responsável que aprovou o destino:**
- **Referência ao local (somente link ou identificador não sensível):**
- **Permissões necessárias:**
- **Prazo de retenção / regra aplicável:**

## 4. Dependências e ciclo de vida

- **Integrações ou processos dependentes:**
- **Frequência de atualização:**
- **Necessidade de histórico/versionamento:**
- **Necessidade de recuperação/restauração:**
- **Plano de continuidade ou reversão:**

## 5. Decisão de migração

- **Decisão:** manter na origem / migrar / arquivar / eliminar conforme política / pendente
- **Lote ou fase:**
- **Pré-requisitos:**
- **Validação de integridade necessária:**
- **Validação de permissões necessária:**
- **Plano de reversão:**
- **Aprovador da migração:**
- **Data da aprovação:**

Nenhuma migração deve começar sem proprietário, classificação, destino, permissões e plano de reversão aprovados.

## 6. Evidências e encerramento

- **Referência da evidência em local restrito:**
- **Resultado da validação:** PASS / FAIL / BLOCKED / NOT RUN
- **Pendências:**
- **Responsável pelo acompanhamento:**
- **Data de conclusão:**

## Checklist de qualidade

- [ ] Proprietário e responsável operacional identificados.
- [ ] Classificação confirmada pelo responsável competente.
- [ ] Dados sensíveis identificados sem copiá-los para este repositório.
- [ ] Destino oficial e permissões aprovados.
- [ ] Dependências e retenção avaliadas.
- [ ] Plano de migração e reversão documentados, quando aplicável.
- [ ] Evidências armazenadas em local restrito aprovado.
- [ ] Próxima revisão definida.

## Estados recomendados

- **DISCOVERY:** inventário ainda em levantamento.
- **PENDING_OWNER:** falta confirmar proprietário.
- **PENDING_CLASSIFICATION:** classificação não aprovada.
- **PENDING_DESTINATION:** destino ou permissões não aprovados.
- **BLOCKED:** risco ou requisito impeditivo.
- **READY:** pré-requisitos aprovados; execução ainda depende de autorização.
- **MIGRATED:** migração concluída e validada.
- **ARCHIVED:** arquivado conforme política aprovada.
