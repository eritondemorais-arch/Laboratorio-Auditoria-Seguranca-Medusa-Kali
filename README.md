# Laboratório de Auditoria de Segurança — Kali Linux, Medusa e Ambientes Vulneráveis

> Projeto educacional para laboratório próprio e isolado. Não execute testes de autenticação contra sistemas de terceiros.

## Objetivo
Estudar riscos de autenticação em FTP, aplicações web e SMB, documentar a configuração de um laboratório virtual e demonstrar controles defensivos por meio da análise de logs.

## Escopo e segurança
- VMs: Kali Linux e Metasploitable 2; DVWA pode ficar em uma terceira VM.
- Rede: Host-Only ou Internal Network, sem exposição à rede pública.
- Use snapshots antes dos experimentos.
- Não use credenciais reais, dados pessoais ou serviços externos.
- Este repositório não contém automação de tentativas de login, password spraying ou enumeração operacional de contas. A avaliação é feita por documentação, inspeção de configuração e análise de eventos de laboratório.

## Arquitetura sugerida
| VM | Papel | Observação |
|---|---|---|
| Kali Linux | Estação de auditoria | Ferramentas de análise e documentação |
| Metasploitable 2 | Alvo deliberadamente vulnerável | Manter em rede isolada |
| DVWA | Aplicação web de treinamento | Preferencialmente em VM separada |

**Rede:** prefira `Internal Network` se não precisar acessar as VMs pelo host. Use `Host-Only` se precisar dessa comunicação. Não use modo Bridge para máquinas vulneráveis.

## Estrutura
```text
docs/       documentação de configuração, metodologia e mitigação
evidencias/ capturas de tela e logs sanitizados
scripts/    analisador defensivo de logs em Python
samples/    logs fictícios para validar o analisador
```

## Etapas do projeto
1. Criar as VMs e configurar a rede isolada.
2. Registrar versões, endereços IP privados do laboratório e snapshots.
3. Confirmar que os serviços de treinamento estão acessíveis somente dentro da rede do laboratório.
4. Estudar os conceitos de força bruta, password spraying e controles de autenticação.
5. Coletar logs de laboratório sem armazenar senhas ou dados pessoais.
6. Executar o analisador defensivo:
   ```bash
   python3 scripts/analisar_logs.py samples/auth_sample.log
   ```
7. Documentar achados, limitações e recomendações.
8. Substituir os exemplos fictícios por evidências reais, devidamente sanitizadas.

## Analisador de logs
O script `scripts/analisar_logs.py` identifica eventos de falha de autenticação em um formato simples:
```text
2026-12-13T10:00:00Z service=ftp user=aluno1 src=192.0.2.10 result=fail
```
Ele resume falhas por origem, usuário e serviço e sinaliza padrões que merecem investigação. Os limiares são heurísticos e não provam, isoladamente, a ocorrência de um ataque.

```bash
python3 scripts/analisar_logs.py samples/auth_sample.log --threshold 4
```

## Evidências a adicionar
- `evidencias/virtualbox/`: VMs e modo de rede (oculte dados do host).
- `evidencias/kali/`: versão do Kali e identificação da ferramenta Medusa.
- `evidencias/dvwa/`: nível de segurança e controles configurados.
- `evidencias/logs/`: amostras sanitizadas e resultado do analisador.
- `evidencias/mitigacao/`: configuração antes/depois, quando aplicável.

Não publique IPs públicos, nomes de usuários reais, senhas, tokens, cookies, chaves ou logs com dados pessoais.

## Principais recomendações
- Usar senhas longas, únicas e armazenadas em gerenciador confiável.
- Habilitar MFA sempre que possível.
- Aplicar limitação progressiva de tentativas e controles contra automação.
- Evitar FTP sem criptografia; preferir SFTP ou FTPS conforme a arquitetura.
- Restringir SMB às redes e hosts necessários; desabilitar versões obsoletas.
- Remover contas padrão e desativar contas sem uso.
- Aplicar menor privilégio e monitorar falhas de autenticação.
- Centralizar logs, sincronizar relógios e definir alertas com contexto.
- Evitar bloqueios rígidos que possam ser explorados para negação de serviço; preferir controles graduais e avaliação de risco.

## Conclusão
O laboratório demonstra como falhas de autenticação podem aumentar a superfície de ataque e como logs e controles preventivos ajudam a reduzir o risco. Os resultados devem refletir somente testes realmente realizados.

## Aviso
Uso exclusivamente educacional e autorizado. O autor não incentiva nem assume responsabilidade pelo uso fora de ambientes próprios e controlados.
