# Metodologia de avaliação

## Objetivo
Avaliar a exposição a tentativas indevidas de autenticação e a capacidade de detectar padrões anormais, sem automatizar tentativas de login.

## Cenários
### FTP
- Identificar se o serviço é necessário.
- Verificar se há criptografia adequada.
- Conferir política de contas e registros de autenticação.
- Registrar se há controles de limitação e alertas.

### DVWA / aplicação web
- Inspecionar controles de autenticação e gerenciamento de sessão.
- Verificar mensagens de erro genéricas, proteção contra automação e política de senha.
- Observar se falhas são registradas sem gravar segredos.

### SMB
- Verificar exposição e necessidade do serviço.
- Conferir versão/protocolo habilitado e restrições de rede.
- Avaliar política de contas, privilégios e auditoria de eventos.

## Registro de cada observação
| Campo | Descrição |
|---|---|
| ID | Identificador do achado |
| Cenário | FTP, Web ou SMB |
| Evidência | Arquivo ou captura |
| Observação | O que foi constatado |
| Risco | Baixo, médio ou alto, com justificativa |
| Recomendação | Ação corretiva |
| Reteste | Resultado após mitigação |

## Limitações
Uma sequência de falhas pode ter causas legítimas, como senha digitada incorretamente ou serviço mal configurado. Correlacione horário, origem, conta, serviço e contexto antes de classificar um evento.
