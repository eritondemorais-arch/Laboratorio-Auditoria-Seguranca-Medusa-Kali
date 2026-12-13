# Arquitetura do laboratório

## Topologia
- Kali Linux: estação de estudo e análise.
- Metasploitable 2: sistema intencionalmente vulnerável para treinamento.
- DVWA: aplicação web didática; pode residir em VM separada.

## Rede
Use `Internal Network` para comunicação apenas entre VMs. Use `Host-Only` quando for necessário que o host acesse as VMs. Não conecte sistemas vulneráveis em modo Bridge.

## Controles de segurança
1. Criar snapshots antes de alterar configurações.
2. Desabilitar compartilhamento de pastas e área de transferência, se não forem necessários.
3. Não reutilizar senhas pessoais.
4. Não habilitar encaminhamento de portas para a internet.
5. Ao terminar, desligar as VMs e restaurar snapshots, se necessário.

## Inventário a preencher
| Item | Valor |
|---|---|
| Versão do VirtualBox | A preencher |
| Versão do Kali | A preencher |
| Versão do Metasploitable | A preencher |
| Versão do DVWA | A preencher |
| Nome da rede virtual | A preencher |
| Data da configuração | A preencher |
