# Cliente experimental

O client.py implementa o envio de mensagens
sintéticas através de JSON sobre TCP.

## Características

- Comunicação exclusivamente com localhost.
- Porta predefinida: 9001.
- Uma mensagem por ligação.
- Timeout de cinco segundos.
- Validação dos campos obrigatórios.
- Validação da resposta do servidor.
- Sem dependências externas.

## Utilização

python client.py --from alice --to bob --body "teste"

Os pseudónimos e conteúdos utilizados nas
experiências devem ser inteiramente fictícios.

Uma resposta positiva confirma a aceitação
ao nível do protocolo, mas não comprova
a entrega ao destinatário.

A validação integrada é realizada separadamente.
