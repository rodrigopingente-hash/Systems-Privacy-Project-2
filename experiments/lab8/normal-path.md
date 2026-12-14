# Baseline de funcionamento normal

## Configuração

- Threshold: 5 mensagens.
- Participantes sintéticos.
- Comunicação exclusivamente local.
- Proxy em modo fail-open.
- Servidor de controlo ausente.
- Uma execução experimental.

## Resultados

Foram enviadas, aceites e entregues cinco
mensagens, sem perdas observadas.

Ordem de envio: 1, 2, 3, 4, 5.
Ordem de receção: 5, 2, 4, 3, 1.

Quatro mensagens mudaram de posição.

## Ocorrência de integridade

O manifesto inicial foi calculado antes
do encerramento dos processos.

O log do Proxy apresentou posteriormente
uma divergência SHA-256.

Os restantes três logs mantiveram
os hashes originais.

Os metadados indicam uma alteração do log
do Proxy cerca de 23,4 ms após a última
escrita do manifesto.

A hipótese de escrita durante o encerramento
é sustentada pela mensagem final do Proxy.

O resultado da verificação do prefixo
original encontra-se em integrity-diagnosis.json.

O manifesto original foi preservado.
Foi criado um manifesto final após
confirmação da estabilidade dos logs.

O script foi corrigido para encerrar
os processos antes do cálculo dos hashes.

## Limitações

A taxa de entrega refere-se exclusivamente
a esta execução.

A reordenação não demonstra uniformidade
estatística das permutações.

A interface HTTP do servidor de controlo
não foi validada.

A eficácia do ataque N-1 não foi avaliada.

A correção do encerramento foi validada
sintaticamente, mas ainda não foi executada
numa nova experiência.
