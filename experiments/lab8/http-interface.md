# Validação da interface HTTP

Foi desenvolvido um servidor de controlo local
utilizando HTTP/1.1 e a biblioteca padrão do Python.

A implementação permite validar os endpoints
/message e /batch sem executar lógica adversarial.

Foram realizados seis testes funcionais:

- Disponibilidade do servidor.
- Resposta de encaminhamento normal.
- Aceitação de notificações de lotes.
- Rejeição de JSON inválido.
- Rejeição de objetos incompatíveis.
- Rejeição de endpoints desconhecidos.

O servidor foi encerrado antes do cálculo
dos hashes das evidências.

Esta avaliação não demonstra a integração
completa com o Proxy nem a eficácia do ataque N-1.

O servidor de controlo não substitui
o Attack Server exigido no enunciado.
