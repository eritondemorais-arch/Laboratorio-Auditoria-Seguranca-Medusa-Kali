# Configuração do ambiente

## 1. VirtualBox
- Criar a VM Kali Linux a partir da imagem oficial.
- Importar/criar a VM Metasploitable 2 conforme a documentação oficial do laboratório.
- Criar uma VM adicional para DVWA, se possível.
- Configurar os adaptadores na mesma rede `Internal Network` ou em rede `Host-Only`, conforme a necessidade.
- Não usar Bridge nem encaminhamento de portas para serviços vulneráveis.

## 2. Verificações
- Registrar nome e endereço IP privado de cada VM.
- Confirmar que as VMs se comunicam apenas no segmento do laboratório.
- Confirmar que não há interfaces adicionais conectando a VM vulnerável à rede externa.
- Fazer snapshot de cada VM.

## 3. Medusa
Registre a versão instalada e consulte a ajuda e a documentação oficial para conhecer os módulos suportados. Neste projeto, a ferramenta é estudada conceitualmente; não há comandos de tentativa automatizada de credenciais.

## 4. DVWA
Instale somente em ambiente de treinamento isolado. Registre o nível de segurança selecionado e os controles observados. Não exponha a aplicação à internet.

## 5. Evidências
Inclua capturas de tela que mostrem a configuração de rede e as versões, ocultando dados pessoais e informações do host.
