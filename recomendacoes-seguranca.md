# Recomendações de segurança

## Identidade e autenticação
- Senhas longas e exclusivas; bloquear senhas conhecidas como comprometidas quando houver solução para isso.
- MFA para contas administrativas e acesso remoto.
- Remover contas padrão e desativar contas sem uso.
- Menor privilégio e revisão periódica de permissões.

## Proteção contra tentativas automatizadas
- Rate limiting por conta e por origem, com limites adaptativos.
- Atrasos progressivos e detecção de padrões distribuídos.
- Alertas para falhas em múltiplas contas e origens incomuns.
- Evitar mensagens que revelem se uma conta existe.
- Projetar bloqueios com cuidado para não facilitar negação de serviço.

## Serviços
- FTP sem criptografia deve ser substituído por SFTP ou FTPS, conforme os requisitos.
- Restringir SMB por firewall e segmentação; desabilitar SMBv1.
- Expor somente serviços necessários.

## Monitoramento
- Centralizar logs e sincronizar relógios.
- Não registrar senhas, tokens, cookies ou dados sensíveis.
- Definir retenção, controle de acesso e alertas.
- Investigar eventos com contexto e documentar falsos positivos.
